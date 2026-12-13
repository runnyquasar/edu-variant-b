"""
Клиент команды B: вызывает C (POST /applications) только при ALLOWED
URL соседа берётся из NEIGHBOR_URL (по умолчанию http://localhost:8083)
"""
import os
import json
import sys
import httpx
import time

NEIGHBOR_URL = os.environ.get("NEIGHBOR_URL", "http://localhost:8083")
TIMEOUT = 3


def call_applications(learner_id, course_id, cohort_id, decision, eligibility_id, trace_id):
    if decision != "ALLOWED":
        return {"step": "B→C", "skipped": True, "reason": "Decision is not ALLOWED", "traceId": trace_id}

    headers = {"X-Trace-Id": trace_id, "Content-Type": "application/json"}
    body = {
        "learnerId": learner_id,
        "courseId": course_id,
        "cohortId": cohort_id,
        "decision": decision,
        "eligibilityId": eligibility_id,
    }
    start = time.time()
    try:
        resp = httpx.post(f"{NEIGHBOR_URL}/applications", json=body, headers=headers, timeout=TIMEOUT)
        duration_ms = int((time.time() - start) * 1000)
        return {
            "step": "B→C",
            "status": resp.status_code,
            "body": resp.json() if resp.text else None,
            "traceId": trace_id,
            "durationMs": duration_ms,
        }
    except httpx.TimeoutException:
        return {"step": "B→C", "error": "TIMEOUT", "traceId": trace_id, "timeout": TIMEOUT}
    except Exception as e:
        return {"step": "B→C", "error": str(e), "traceId": trace_id}


if __name__ == "__main__":
    input_data = json.loads(sys.stdin.read())
    result = call_applications(
        learner_id=input_data["learnerId"],
        course_id=input_data["courseId"],
        cohort_id=input_data["cohortId"],
        decision=input_data.get("decision"),
        eligibility_id=input_data.get("eligibilityId"),
        trace_id=input_data.get("traceId", "trace-001"),
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
