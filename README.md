🚀 AI Finance Advisor – Full Stack Expense Tracker

A full-stack expense tracking web application built using FastAPI (Backend) and React + Vite (Frontend) with secure JWT authentication, real-time transaction tracking, and financial summaries.
Designed to be extended with AI-based financial advice, voice input, and receipt scanning.

✨ Features

✅ User Registration & Secure Login (JWT आधारित Authentication)

✅ Add Income & Expense Transactions

✅ Real-Time Transaction List

✅ Financial Summary (Total Income, Expense & Savings)

✅ Protected APIs

✅ React Frontend + FastAPI Backend Integration

🟡 Planned:

🎙 Voice-based expense input

🤖 AI financial advisor

📷 Receipt scanning using YOLO + OCR

🛠 Tech Stack
Backend:

FastAPI

SQLAlchemy ORM

SQLite / PostgreSQL (can be upgraded)

JWT Authentication

Pydantic

Frontend:

React.js

Vite

JavaScript

Fetch API

Tools:

Git & GitHub

VS Code

Postman / Swagger

📐 Project Architecture
React Frontend  →  FastAPI Backend  →  SQLAlchemy ORM  →  Database
                    ↓
                JWT Authentication

📂 Folder Structure
ai-finance-advisor/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── auth.py
│   │   └── routers/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Login.jsx
│   │   │   └── Dashboard.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
│
├── .gitignore
└── README.md

⚙️ Setup Instructions
✅ Backend Setup
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload


Backend runs on:

http://127.0.0.1:8000


Swagger Docs:

http://127.0.0.1:8000/docs

✅ Frontend Setup
cd frontend
npm install
npm run dev


Frontend runs on:

http://localhost:5173

🔐 Authentication Flow

User registers via /users/register

User logs in via /users/login

Backend returns JWT Token

Token is sent in:

Authorization: Bearer <token>


Protected routes become accessible

📊 API Endpoints
User:

POST /users/register

POST /users/login

Transactions:

GET /transactions

POST /transactions

GET /transactions/summary

✅ Resume Highlights

Full-stack development using FastAPI & React

JWT-based Authentication

Real-time Transaction & Summary APIs

Secure REST API Design

Live Frontend–Backend Integration

🚀 Future Enhancements

AI-based financial advice using LLMs

Voice-based expense input

Receipt scanning using YOLO + OCR

Charts & analytics dashboards

Cloud deployment

👩‍💻 Developer

Aditi (3rd Year Student)
Built as a real-world FinTech + AI-ready project for internships & placements.
