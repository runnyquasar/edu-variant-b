# EdTech — Вариант B. Допуск

Ты отвечаешь за сервис **«Допуск»**. Твоя задача — реализовать метод `POST /eligibility-checks`.

## Требования к методу

- **B-1.** Тело запроса: learnerId, courseId, cohortId — строки.
- **B-2.** При подтверждённом допуске → 200, `decision = ALLOWED` + непустой `eligibilityId`.
- **B-3.** При отказе/отсутствии записи → 200, `decision = DENIED`, без eligibilityId.
- **B-4.** Некорректная структура → 422.
- **B-5.** X-Trace-Id обязателен в заголовке.

## Запуск

```bash
docker compose up --build -d
curl http://localhost:8082/healthz
curl -X POST http://localhost:8082/eligibility-checks \
  -H "Content-Type: application/json" \
  -H "X-Trace-Id: test-1" \
  -d '{"learnerId":"learner-001","courseId":"course-sys-api","cohortId":"cohort-2025-q1"}'
```

## Интеграция с соседом (команда C)

Твой клиент вызывает сервис C (`POST /applications`) только при `ALLOWED`.

### 1. Пробрось свой сервис наружу

```bash
ngrok http 8082
```
Скопируй URL и отправь команде A (они вызывают тебя).

### 2. Получи URL сервиса C

Команда C пришлёт URL. Например: `https://ghi789.ngrok-free.app`

### 3. Вызови реальный сервис C (только если ALLOWED)

```bash
echo '{"learnerId":"learner-001","courseId":"course-sys-api","cohortId":"cohort-2025-q1","decision":"ALLOWED","eligibilityId":"elig-abc","traceId":"trace-001"}' | \
  NEIGHBOR_URL=https://ghi789.ngrok-free.app python clients/team-b/client.py
```
