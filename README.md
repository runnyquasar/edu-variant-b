# EdTech — Вариант B. Допуск

Ты отвечаешь за сервис **«Допуск»**. Твоя задача — реализовать метод `POST /eligibility-checks`.

## Требования к методу

- **B-1.** Тело запроса: learnerId, courseId, cohortId — строки.
- **B-2.** При подтверждённом допуске → 200, `decision = ALLOWED` + непустой `eligibilityId`.
- **B-3.** При отказе/отсутствии записи → 200, `decision = DENIED`, без eligibilityId.
- **B-4.** Некорректная структура → 422.
- **B-5.** X-Trace-Id обязателен в заголовке.

## Входные данные

| Поле | Тип | Обяз. | Пример |
|------|-----|-------|--------|
| X-Trace-Id (header) | string | Да | trace-edtech-001 |
| learnerId | string | Да | learner-001 |
| courseId | string | Да | course-17 |
| cohortId | string | Да | cohort-12 |

## Ответы

| HTTP | Поле | Тип | Обяз. | Пример |
|------|------|-----|-------|--------|
| 200 | decision | string | Да | ALLOWED / DENIED |
| 200 | eligibilityId | string | При ALLOWED | elig-71 |

## Твой клиент

Вызывай сервис C (POST /applications) **только при ALLOWED**. Передай learnerId, courseId, cohortId, decision и eligibilityId.

## Запуск

```bash
docker compose up --build -d
curl http://localhost:8082/healthz
curl -X POST http://localhost:8082/eligibility-checks -H "Content-Type: application/json" -H "X-Trace-Id: test-1" -d '{"learnerId":"learner-001","courseId":"course-sys-api","cohortId":"cohort-2025-q1"}'
```
