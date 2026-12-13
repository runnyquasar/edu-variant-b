"""
Service B — Eligibility Check (готовая реализация)
POST /eligibility-checks
"""
import time
import uuid
from fastapi import FastAPI, Header
from fastapi.responses import JSONResponse
from starlette.requests import Request

app = FastAPI(title="Eligibility Service", version="1.0.0")

# Учебная таблица допусков
ELIGIBILITY = {
    ("learner-001", "course-sys-api", "cohort-2025-q1"): "ALLOWED",
    ("learner-003", "course-sys-api", "cohort-2025-q1"): "ALLOWED",
    ("learner-002", "course-sys-api", "cohort-2025-q1"): "DENIED",
}


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "eligibility"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/eligibility-checks")
async def check_eligibility(
    request: Request,
    x_trace_id: str = Header(None),
):
    start = time.time()

    if x_trace_id is None:
        duration_ms = int((time.time() - start) * 1000)
        return JSONResponse(
            status_code=422,
            content={"code": "MISSING_TRACE_ID", "durationMs": duration_ms},
        )

    try:
        body = await request.json()
        learner_id = body["learnerId"]
        course_id = body["courseId"]
        cohort_id = body["cohortId"]
    except Exception:
        duration_ms = int((time.time() - start) * 1000)
        return JSONResponse(
            status_code=422,
            content={"code": "INVALID_REQUEST", "message": "learnerId, courseId, cohortId required", "durationMs": duration_ms},
        )

    key = (learner_id, course_id, cohort_id)
    decision = ELIGIBILITY.get(key, "DENIED")
    duration_ms = int((time.time() - start) * 1000)

    if decision == "ALLOWED":
        return {
            "decision": "ALLOWED",
            "eligibilityId": str(uuid.uuid4())[:8],
            "traceId": x_trace_id,
            "durationMs": duration_ms,
        }
    return {
        "decision": "DENIED",
        "traceId": x_trace_id,
        "durationMs": duration_ms,
    }
