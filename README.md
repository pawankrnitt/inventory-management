# 📦 Inventory Management System

A full-stack, dynamic Inventory Management System built with React, Vite, FastAPI, and PostgreSQL. It features real-time stock tracking, order management, and customer directories—all wrapped in a beautifully styled, responsive user interface.

## 🚀 Features
- **Interactive Dashboard:** High-level metrics, total stock valuation, and low-stock alerts.
- **Product Management:** Add, edit, and track product inventory dynamically.
- **Customer Directory:** Register and manage customers.
- **Order Processing:** Place orders, automatically calculate totals, and automatically deduct stock from inventory.
- **Responsive Design:** Beautiful, glassmorphic UI built with pure CSS.

## 🛠️ Tech Stack
- **Frontend:** React, Vite, Axios
- **Backend:** Python, FastAPI, SQLAlchemy
- **Database:** PostgreSQL (with SQLite fallback for local dev)
- **Deployment:** Docker, Docker Compose, Render, Vercel

## 🐳 Quick Start (Docker)
You can spin up the entire application (Database, Backend, and Frontend) using Docker Compose:

```bash
docker-compose up --build
```
- **Frontend:** `http://localhost:5173`
- **Backend API:** `http://localhost:8000`

## 💻 Manual Setup

### 1. Backend (FastAPI)
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### 2. Frontend (Vite)
```bash
cd frontend
npm install
npm run dev
```

## 🌐 Environment Variables
You can configure the backend by creating a `.env` file in the `backend` folder:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/inventory_db
```
*(If no URL is provided, it falls back to a local SQLite database).*

For the frontend, create a `.env` file in the `frontend` folder to point to your live backend:
```env
VITE_API_URL=https://your-backend-url.com
```
