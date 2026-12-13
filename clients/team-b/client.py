"""
Клиент команды B: вызывает C (POST /applications) только при ALLOWED.
TODO: реализуйте HTTP-клиент для вызова сервиса C.
URL сервиса C передаётся через NEIGHBOR_URL.
"""
import os
import json
import sys
import httpx

NEIGHBOR_URL = os.environ.get("NEIGHBOR_URL", "")
TIMEOUT = 3


def call_applications(learner_id, course_id, cohort_id, decision, eligibility_id, trace_id):
    # TODO: реализуйте вызов POST {NEIGHBOR_URL}/applications
    print("TODO: implement call to applications service", file=sys.stderr)
    return {"error": "not implemented"}


if __name__ == "__main__":
    input_data = json.loads(sys.stdin.read())
    result = call_applications(
        learner_id=input_data.get("learnerId"),
        course_id=input_data.get("courseId"),
        cohort_id=input_data.get("cohortId"),
        decision=input_data.get("decision"),
        eligibility_id=input_data.get("eligibilityId"),
        trace_id=input_data.get("traceId", "trace-001"),
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
