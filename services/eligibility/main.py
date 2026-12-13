"""
Service B — Eligibility Check
Каркас: реализуйте метод POST /eligibility-checks по карточке.
"""
from fastapi import FastAPI

app = FastAPI(title="Eligibility Service", version="0.1.0")


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "eligibility"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/eligibility-checks")
def check_eligibility():
    """
    TODO: реализуйте по карточке команды B.
    """
    pass
