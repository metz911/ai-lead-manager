import re
import sqlite3
from contextlib import closing

URGENT = ["urgent", "asap", "next week", "this month", "every day"]
WEAK = ["just curious", "no plans", "free", "maybe", "later"]

def find(words, text):
    return [w for w in words if re.search(rf"\b{w}\b", text.lower())]

def analyse(service, budget, message):
    score = 2 if budget >= 3000 else 1 if budget >= 800 else 0
    reasons = [f"Budget is €{budget:,.0f}"]
    urgent, weak = find(URGENT, message), find(WEAK, message)
    if urgent:
        score += 2
        reasons.append("urgency: " + ", ".join(urgent))
    if weak:
        score -= 2
        reasons.append("low interest: " + ", ".join(weak))
    category = "hot" if score >= 3 else "warm" if score >= 1 else "cold"
    return {
        "category": category,
        "summary": f"Enquiry about {service}",
        "reasoning": "; ".join(reasons),
        "source": "rule-based demo",
    }

if __name__ == "__main__":
    from app.main import DB_PATH
    with closing(sqlite3.connect(DB_PATH)) as con:
        rows = con.execute("SELECT name, service, budget, message FROM leads")
        for name, service, budget, message in rows:
            result = analyse(service, budget, message)
            print(f"{name}: {result['category'].upper()} - {result['reasoning']}")