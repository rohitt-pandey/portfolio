import json
import os
import smtplib
import sqlite3
import urllib.request
from datetime import datetime, timezone
from email.message import EmailMessage
from pathlib import Path
from typing import List, Optional

from dotenv import load_dotenv
from fastapi import BackgroundTasks, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, EmailStr, Field

from rag import PortfolioRAG

try:
    import psycopg
except ImportError:
    psycopg = None

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "inquiries.db"
DATABASE_URL = os.getenv("DATABASE_URL", "").strip()
KNOWLEDGE_DIR = BASE_DIR / "knowledge"
FRONTEND_DIST = BASE_DIR.parent / "frontend" / "dist"

# Initialize Python RAG engine over backend/knowledge/* (.md, .txt, .pdf)
rag_engine = PortfolioRAG(KNOWLEDGE_DIR)


def init_db() -> None:
    if DATABASE_URL and psycopg is not None:
        with psycopg.connect(DATABASE_URL) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS inquiries (
                    id SERIAL PRIMARY KEY,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    email TEXT NOT NULL,
                    budget TEXT NOT NULL,
                    message TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.commit()
    else:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS inquiries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    email TEXT NOT NULL,
                    budget TEXT NOT NULL,
                    message TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )


init_db()

app = FastAPI(title="Portfolio RAG API", version="2.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        os.getenv("FRONTEND_ORIGIN", "*"),
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatTurn(BaseModel):
    sender: str
    text: str


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=1000)
    history: Optional[List[ChatTurn]] = None


class ChatResponse(BaseModel):
    reply: str
    suggestions: List[str]


class ContactRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=120)
    phone: str = Field(..., min_length=5, max_length=40)
    email: EmailStr
    budget: str = Field(..., min_length=2, max_length=80)
    message: str = Field(..., min_length=5, max_length=3000)


def _save_inquiry(req: ContactRequest, created_at: str) -> None:
    params = (
        req.name.strip(),
        req.phone.strip(),
        str(req.email),
        req.budget.strip(),
        req.message.strip(),
        created_at,
    )

    if DATABASE_URL and psycopg is not None:
        with psycopg.connect(DATABASE_URL) as conn:
            conn.execute(
                """
                INSERT INTO inquiries (name, phone, email, budget, message, created_at)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                params,
            )
            conn.commit()
    else:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                """
                INSERT INTO inquiries (name, phone, email, budget, message, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                params,
            )


def _send_email_notification(req: ContactRequest, created_at: str) -> None:
    notify_to = os.getenv("NOTIFY_EMAIL", "rohit.raj.code@gmail.com").strip()
    subject = f"[rohitraj.space] New {req.budget} inquiry from {req.name.strip()}"
    body = (
        f"New portfolio inquiry received at {created_at}\n\n"
        f"Name: {req.name.strip()}\n"
        f"Email: {req.email}\n"
        f"Phone: {req.phone.strip()}\n"
        f"Inquiry Type: {req.budget.strip()}\n\n"
        f"Message:\n{req.message.strip()}\n"
    )

    # Option 1: Resend HTTP API (recommended for PaaS hosts like Render)
    resend_key = os.getenv("RESEND_API_KEY", "").strip()
    if resend_key:
        from_addr = os.getenv("RESEND_FROM", "Portfolio <onboarding@resend.dev>")
        payload = json.dumps(
            {
                "from": from_addr,
                "to": [notify_to],
                "reply_to": str(req.email),
                "subject": subject,
                "text": body,
            }
        ).encode("utf-8")
        request = urllib.request.Request(
            "https://api.resend.com/emails",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {resend_key}",
                "User-Agent": "Portfolio-FastAPI/1.0",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=10):
                return
        except Exception as exc:
            print(f"[email] Resend delivery failed: {exc}")

    # Option 2: Standard SMTP (e.g. Gmail App Password)
    smtp_user = os.getenv("SMTP_USER", "").strip()
    smtp_pass = os.getenv("SMTP_PASSWORD", "").strip()
    if smtp_user and smtp_pass:
        smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com").strip()
        smtp_port = int(os.getenv("SMTP_PORT", "587"))
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = smtp_user
        msg["To"] = notify_to
        msg["Reply-To"] = str(req.email)
        msg.set_content(body)
        try:
            with smtplib.SMTP(smtp_host, smtp_port, timeout=10) as server:
                server.starttls()
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        except Exception:
            pass


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "service": "portfolio-fastapi-rag",
        "storage": "postgresql" if (DATABASE_URL and psycopg is not None) else "sqlite",
        "indexed_files": rag_engine.loaded_files,
        "chunks": len(rag_engine.chunks),
    }


@app.get("/api/knowledge")
def get_knowledge_status():
    return {
        "files": rag_engine.loaded_files,
        "chunks": len(rag_engine.chunks),
    }


@app.post("/api/knowledge/reload")
def reload_knowledge():
    rag_engine.reload()
    return {
        "status": "reloaded",
        "files": rag_engine.loaded_files,
        "chunks": len(rag_engine.chunks),
    }


@app.post("/api/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    history = [turn.model_dump() for turn in (req.history or [])]
    reply, suggestions = rag_engine.answer(req.message, history=history)
    return ChatResponse(reply=reply, suggestions=suggestions)


@app.post("/api/contact")
def submit_contact(req: ContactRequest, background_tasks: BackgroundTasks):
    created_at = datetime.now(timezone.utc).isoformat()
    try:
        _save_inquiry(req, created_at)
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Failed to save inquiry.") from exc

    background_tasks.add_task(_send_email_notification, req, created_at)

    return {
        "status": "ok",
        "message": f"Thanks {req.name.strip()}! Your inquiry has been received.",
    }


if FRONTEND_DIST.exists():
    app.mount("/", StaticFiles(directory=str(FRONTEND_DIST), html=True), name="frontend")
