import sqlite3
from contextlib import closing

from app.main import DB_PATH

# name, email, company, service, budget, message
SAMPLES = [
    ("Anna Demo", "anna@example.com", "Sample Dental", "Booking automation", 5000,
     "We want to start next week. Please call us about online bookings."),
    ("Ben Demo", "ben@example.com", "Sample Agency", "Lead tracking", 3500,
     "We lose enquiries every day and need a solution this month."),
    ("Clara Demo", "clara@example.com", "Sample Florist", "Email automation", 1200,
     "We are comparing options for automatic replies this spring."),
    ("David Demo", "david@example.com", "Sample Gym", "Website chatbot", 900,
     "Could you tell us how a chatbot might answer member questions?"),
    ("Emma Demo", "emma@example.com", "", "General advice", 100,
     "Just curious what automation is. No plans yet."),
    ("Felix Demo", "felix@example.com", "Sample Cafe", "Social media", 0,
     "Looking for free ideas, maybe something later."),
]

with closing(sqlite3.connect(DB_PATH)) as con, con:
    cur = con.executemany(
        "INSERT OR IGNORE INTO leads "
        "(name, email, company, service, budget, message) "
        "VALUES (?, ?, ?, ?, ?, ?)", SAMPLES)
    print(f"Added {cur.rowcount} sample leads")