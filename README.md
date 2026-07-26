# SocialSeed — Image Uploading & Feed Platform

[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)

**SocialSeed** is a lightweight, full-stack micro-social platform that lets users share moments, discover community posts, and engage with media in real time. It combines a high-performance **FastAPI** backend for RESTful media handling with an intuitive, responsive **Streamlit** frontend interface.

---

## Table of Contents

- [Key Features](#key-features)
- [Tech Stack](#tech-stack)
- [System Architecture](#system-architecture)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation & Setup](#installation--setup)
  - [Running the Application](#running-the-application)
- [Project Directory Structure](#project-directory-structure)
- [API Endpoints](#api-endpoints)
- [Environment Configuration](#environment-configuration)
- [Future Enhancements](#future-enhancements)
- [License](#license)

---

## Key Features

- 📸 **Image Uploads**: Upload images with custom captions and instant previews.
- 📰 **Interactive Community Feed**: Real-time post rendering displaying creator profiles, timestamps, media, and captions.
- 🚀 **High-Performance API**: Async REST endpoints powered by FastAPI with auto-generated OpenAPI documentation.
- 🖥️ **Streamlit UI**: Clean, zero-boilerplate user interface for uploading media and browsing feeds without complex web setup.
- 🔒 **Data Validation**: Pydantic-powered schema verification for clean metadata and file format handling.

---

## Tech Stack

| Domain | Technology | Description |
| :--- | :--- | :--- |
| **Backend API** | FastAPI | Asynchronous REST framework for high-throughput uploads |
| **Frontend UI** | Streamlit | Rapid interactive web dashboard for social feeds |
| **Data Validation** | Pydantic | Strict schema definition for API payloads |
| **Storage** | Local File System / S3 | Media storage for uploaded user images |
| **HTTP Client** | Requests / HTTPX | Asynchronous communication between Streamlit & FastAPI |

---

## System Architecture

```text
  +-----------------------+              +-----------------------+
  |                       |  HTTP POST   |                       |
  |   Streamlit Frontend  |------------->|    FastAPI Backend    |
  |  (UI / Feed Browser)  |  (Image/Cap) |   (REST API Server)   |
  |                       |              |                       |
  +-----------------------+              +-----------+-----------+
              ^                                      |
              |              HTTP GET                | Writes Media
              +--------------------------------------+ & Metadata
                                                     v
                                         +-----------------------+
                                         |  Storage & Database   |
                                         |  (Image Dir / DB)     |
                                         +-----------------------+
