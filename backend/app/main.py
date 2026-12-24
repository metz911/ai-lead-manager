from fastapi import FastAPI

app = FastAPI(title="AI Lead Management System (Demo)")

@app.get("/api/health")
def health():
    return {"status": "ok"}
