import sqlite3
from contextlib import closing
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.analyzer import analyse
from app.notify import notify

DB_PATH = Path(__file__).resolve().parent.parent / "leads.db"

with closing(sqlite3.connect(DB_PATH)) as con, con:
    con.execute("""CREATE TABLE IF NOT EXISTS leads (
        id INTEGER PRIMARY KEY,
        name TEXT, email TEXT, company TEXT,
        service TEXT, budget REAL, message TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    con.execute("CREATE UNIQUE INDEX IF NOT EXISTS one_enquiry "
                "ON leads (lower(email), lower(message))")
    existing = [row[1] for row in con.execute("PRAGMA table_info(leads)")]
    for column in ["category", "summary", "reasoning", "source"]:
        if column not in existing:
            con.execute(f"ALTER TABLE leads ADD COLUMN {column} TEXT")
    old = con.execute("SELECT id, service, budget, message FROM leads "
                      "WHERE category IS NULL").fetchall()
    for lead_id, service, budget, message in old:
        con.execute(
            "UPDATE leads SET category=:category, summary=:summary, "
            "reasoning=:reasoning, source=:source WHERE id=:id",
            {**analyse(service, budget, message), "id": lead_id})

app = FastAPI(title="AI Lead Management System (Demo)")

class Enquiry(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    company: str = Field(default="", max_length=100)
    service: str = Field(min_length=2, max_length=100)
    budget: float = Field(ge=0, allow_inf_nan=False)
    message: str = Field(min_length=10, max_length=2000)

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/leads")
def list_leads():
    with closing(sqlite3.connect(DB_PATH)) as con:
        con.row_factory = sqlite3.Row
        rows = con.execute("SELECT * FROM leads ORDER BY id DESC")
        return [dict(row) for row in rows]

@app.post("/api/leads", status_code=201)
def create_lead(lead: Enquiry):
    data = lead.model_dump()
    data.update(analyse(lead.service, lead.budget, lead.message))
    try:
        with closing(sqlite3.connect(DB_PATH)) as con, con:
            cur = con.execute(
                "INSERT INTO leads (name, email, company, service, budget, "
                "message, category, summary, reasoning, source) VALUES "
                "(:name, :email, :company, :service, :budget, "
                ":message, :category, :summary, :reasoning, :source)", data)
    except sqlite3.IntegrityError:
        raise HTTPException(409, "Duplicate enquiry")
    notify(data)
    return {"id": cur.lastrowid, "message": "Enquiry saved"}
from typing import Literal

with closing(sqlite3.connect(DB_PATH)) as con, con:
    columns = [row[1] for row in con.execute("PRAGMA table_info(leads)")]
    if "status" not in columns:
        con.execute("ALTER TABLE leads ADD COLUMN status TEXT DEFAULT 'new'")

class StatusUpdate(BaseModel):
    status: Literal["new", "contacted", "closed"]

@app.patch("/api/leads/{lead_id}")
def update_status(lead_id: int, update: StatusUpdate):
    with closing(sqlite3.connect(DB_PATH)) as con, con:
        cur = con.execute("UPDATE leads SET status=? WHERE id=?",
                          (update.status, lead_id))
    if cur.rowcount == 0:
        raise HTTPException(404, "Lead not found")
    return {"status": update.status}
from app.drafts import router as drafts_router
app.include_router(drafts_router)
