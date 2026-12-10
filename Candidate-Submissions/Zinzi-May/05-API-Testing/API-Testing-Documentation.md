# API Testing Documentation

## REST fundamentals

An API exposes resources through URLs. HTTP methods express intent: GET reads, POST creates, PUT replaces/updates, PATCH partially updates, DELETE removes. A request can include a method, URL, headers, query parameters and body. A response includes status code, headers and optional body. JSON is a common representation. Validate the contract and behavior, not only that a response arrived.

## Practice service and constraints

This collection targets JSONPlaceholder at `https://jsonplaceholder.typicode.com`. It is a public demonstration service. POST/PUT/DELETE responses are simulated and writes are not persisted; do not infer database persistence from a success-shaped response. Do not send sensitive data or high-volume traffic.

## Requests covered

| Method | Endpoint | Purpose | Typical expected status |
|---|---|---|---|
| GET | `/posts/1` | Read one post | 200 |
| GET | `/posts/999999` | Unknown resource | 404 |
| POST | `/posts` | Demonstrate create contract | 201 |
| PUT | `/posts/1` | Demonstrate full update response | 200 |
| DELETE | `/posts/1` | Demonstrate delete response | 200 |

JSONPlaceholder documents some behavior as fixture-driven; validate returned fields and status, but do not assume mutation persists.

## Request headers and bodies

Set `Accept: application/json` for reads and `Content-Type: application/json` when sending JSON. Example request body:

```json
{"title":"QA sample post","body":"Synthetic API test data","userId":1}
```

Keep tokens and real personal data out of examples. JSONPlaceholder does not require authentication for these demonstration routes.

## Response validation

Check expected status, JSON content type where applicable, parseability, required fields and types, resource identity, safe response time observation, and headers as appropriate. Negative cases include unknown IDs, missing/invalid fields (service behavior may be permissive), malformed JSON and unsupported methods only when safe and documented. Distinguish an API contract assertion from a product rule.

## HTTP status quick reference

- `200 OK`: successful read/update or service-defined success.
- `201 Created`: resource creation accepted.
- `204 No Content`: successful operation without a body.
- `400 Bad Request`: invalid request syntax/input.
- `401 Unauthorized` / `403 Forbidden`: authentication/authorization failure.
- `404 Not Found`: resource/route unavailable.
- `405 Method Not Allowed`: method unsupported.
- `429 Too Many Requests`: rate limit.
- `5xx`: server-side failure.

The service’s actual response may differ by endpoint; use documented contract and observed evidence.

