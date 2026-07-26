from fastapi import FastAPI, HTTPException, File, UploadFile, Form, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from contextlib import asynccontextmanager
from app.users import auth_backend, current_active_user, fastapi_users
from app.db import create_db_and_tables, get_async_session
from app.models import Post, User, UserRead, UserCreate, UserUpdate
from app.images import imagekit


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

# ✅ AUTH ROUTES
app.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix="/auth/jwt",
    tags=["auth"],
)

app.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix="/auth",
    tags=["auth"],
)

app.include_router(
    fastapi_users.get_reset_password_router(),
    prefix="/auth",
    tags=["auth"],
)

app.include_router(
    fastapi_users.get_verify_router(UserRead),
    prefix="/auth",
    tags=["auth"],
)

app.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
    prefix="/users",
    tags=["users"],
)

# ✅ UPLOAD (Protected)
@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    caption: str = Form(""),
    user: User = Depends(current_active_user),
    session: AsyncSession = Depends(get_async_session),
):
    file_bytes = await file.read()

    upload_result = imagekit.files.upload(
        file=file_bytes,
        file_name=file.filename
    )

    if not upload_result.url:
        raise HTTPException(status_code=400, detail="Upload failed")

    post = Post(
        user_id=user.id,
        caption=caption,
        url=upload_result.url,
        file_type="video" if file.content_type.startswith("video/") else "image",
        file_name=upload_result.name,
    )

    session.add(post)
    await session.commit()
    await session.refresh(post)

    return {
        "id": post.id,
        "caption": post.caption,
        "url": post.url,
        "file_type": post.file_type,
        "file_name": post.file_name,
        "created_at": post.created_at,
    }


# ✅ FEED (Protected)
@app.get("/feed")
async def get_feed(
    user: User = Depends(current_active_user),
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(Post).order_by(Post.created_at.desc())
    )
    posts = result.scalars().all()

    result = await session.execute(select(User))
    users = result.scalars().all()  # ✅ FIXED

    user_dict = {u.id: u.email for u in users}

    return {
        "posts": [
            {
                "id": post.id,
                "user_id": post.user_id,
                "caption": post.caption,
                "url": post.url,
                "file_type": post.file_type,
                "file_name": post.file_name,
                "created_at": post.created_at.isoformat(),
                "is_owner": post.user_id == user.id,
                "email": user_dict.get(post.user_id, "Unknown"),
            }
            for post in posts
        ]
    }


# ✅ DELETE POST (Owner Only)
@app.delete("/posts/{post_id}")
async def delete_post(
    post_id: int,
    user: User = Depends(current_active_user),
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(Post).where(Post.id == post_id)
    )
    post = result.scalars().first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if post.user_id != user.id:
        raise HTTPException(
            status_code=403,
            detail="You don't have permission to delete this post.",
        )

    await session.delete(post)
    await session.commit()

    return {"message": "Post deleted successfully"}