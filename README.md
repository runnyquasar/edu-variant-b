# EdTech — Вариант B. Допуск

Ты отвечаешь за сервис **«Допуск»**. Твоя задача — реализовать метод `POST /eligibility-checks`, написать HTTP-клиент для вызова сервиса C, и провести реверс-инжиниринг сервиса C.

## Задание

### 1. Реализуй свой метод

Метод: `POST /eligibility-checks`

**Требования:**

- **B-1.** Тело запроса требует learnerId, courseId и cohortId. Все три поля — строки.
- **B-2.** Если для этой тройки есть подтверждённый допуск → 200, decision = ALLOWED и непустой eligibilityId.
- **B-3.** При отказе или отсутствии записи → 200, decision = DENIED. Поле eligibilityId отсутствует.
- **B-4.** При некорректной структуре тела → 422.
- **B-5.** X-Trace-Id обязателен во входном HTTP-заголовке.

**Входные данные:**

| Поле | Тип | Обяз. | Пример |
|------|-----|-------|--------|
| X-Trace-Id (header) | string | Да | trace-edtech-001 |
| learnerId | string | Да | learner-001 |
| courseId | string | Да | course-17 |
| cohortId | string | Да | cohort-12 |

**Ответы:**

| HTTP | Поле | Тип | Обяз. | Пример |
|------|------|-----|-------|--------|
| 200 | decision | string | Да | ALLOWED / DENIED |
| 200 | eligibilityId | string | При ALLOWED | elig-71 |

**Нефункциональные требования:**

| НФТ | Требование |
|-----|-----------|
| Наблюдаемость | Зафиксируй X-Trace-Id, HTTP-метод, путь, статус и длительность в мс |
| Таймаут | Предельное время ожидания ответа соседнего API — 3 с |
| Учебные данные | Используй синтетические данные |

### 2. Напиши HTTP-клиент для вызова сервиса C

Клиент команды B вызывает `POST /applications` сервиса C **только при ALLOWED**.

Передай learnerId, courseId, cohortId, decision и eligibilityId из контекста и ответа B.

URL сервиса C передаётся через `NEIGHBOR_URL`.

### 3. Интеграция через ngrok

1. Запусти свой сервис: `docker compose up --build -d`
2. Пробрось наружу: `ngrok http 8082`
3. Отправь свой ngrok URL команде A (они вызывают тебя)
4. Получи URL сервиса C от команды C
5. Вызови C: `echo '{"learnerId":"...","courseId":"...","cohortId":"...","decision":"ALLOWED","eligibilityId":"...","traceId":"..."}' | NEIGHBOR_URL=https://C_URL python clients/team-b/client.py`

### 4. Реверс-инжиниринг сервиса C

После вызова реального сервиса C через ngrok, восстанови 3–5 требований к его методу `POST /applications`.

**Как провести:**

1. **Сначала** — только трасса вызова C и возможность контрольного вызова
2. **Затем** — сверка с опубликованным OpenAPI сервиса C
3. **После сдачи черновика** — раскрытие карточки C

**Для каждого требования укажи:**
- Формулировку
- Уровень уверенности (высокий / средний / низкий)
- Доказательство: трасса, OpenAPI, или контрольный запрос

**Пример:**
> Команда B видела, что при передаче ALLOWED + eligibilityId сервис C вернул 201 с applicationId. Это подтверждает, что сервис C регистрирует заявку при подтверждённом допуске. Из одного успешного ответа нельзя установить, что происходит при DENIED.

**Что сдать:**
- Восстановленные требования (3–5 штук) со ссылками на доказательства
- Минимум один открытый вопрос
- Отметь: какие правила обнаружились только при раскрытии карточки C

## Запуск

```bash
docker compose up --build -d
curl http://localhost:8082/healthz
curl -X POST http://localhost:8082/eligibility-checks -H "Content-Type: application/json" -H "X-Trace-Id: test-1" -d '{"learnerId":"learner-001","courseId":"course-sys-api","cohortId":"cohort-2025-q1"}'
curl http://localhost:8082/openapi.json
```

## Фикстуры

| Профиль | courseCode | learnerId | Ожидание |
|---------|-----------|-----------|----------|
| happy | SYS-API | learner-001 | ALLOWED |
| happy2 | SYS-API | learner-003 | ALLOWED |
| denied | SYS-API | learner-002 | DENIED |
