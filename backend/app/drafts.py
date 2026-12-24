import sqlite3
from contextlib import closing
from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict, Field

DB_PATH = Path(__file__).resolve().parent.parent / "leads.db"
router = APIRouter(prefix="/api/leads/{lead_id}/draft")
NEXT_STEP = {
    "hot": "Could we arrange a short call this week?",
    "warm": "Would you like a short call to compare options?",
    "cold": "Feel free to reply with any questions.",
}

with closing(sqlite3.connect(DB_PATH)) as con, con:
    con.execute("CREATE TABLE IF NOT EXISTS drafts (lead_id INTEGER PRIMARY KEY, "
                "subject TEXT, body TEXT, approved INTEGER DEFAULT 0)")

class Draft(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    subject: str = Field(min_length=3, max_length=200)
    body: str = Field(min_length=10, max_length=5000)
    approved: bool = False

@router.post("")
def open_draft(lead_id: int):
    with closing(sqlite3.connect(DB_PATH)) as con, con:
        lead = con.execute("SELECT name, service, category FROM leads WHERE id=?",
                           (lead_id,)).fetchone()
        if not lead:
            raise HTTPException(404, "Lead not found")
        name, service, category = lead
        body = (f"Hi {name},\n\nThank you for your enquiry about {service}. "
                f"{NEXT_STEP[category]}\n\nBest regards,\nYour team")
        con.execute("INSERT OR IGNORE INTO drafts (lead_id, subject, body) "
                    "VALUES (?, ?, ?)", (lead_id, f"Your enquiry: {service}", body))
        subject, body, approved = con.execute(
            "SELECT subject, body, approved FROM drafts WHERE lead_id=?",
            (lead_id,)).fetchone()
    return {"subject": subject, "body": body, "approved": bool(approved)}

@router.put("")
def save_draft(lead_id: int, draft: Draft):
    with closing(sqlite3.connect(DB_PATH)) as con, con:
        cur = con.execute(
            "UPDATE drafts SET subject=?, body=?, approved=? WHERE lead_id=?",
            (draft.subject, draft.body, draft.approved, lead_id))
    if cur.rowcount == 0:
        raise HTTPException(404, "Draft not found")
    return draft