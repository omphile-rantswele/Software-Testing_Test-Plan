# API Test Cases

**Status:** Designed for JSONPlaceholder; not executed. Actual result/status remain unrecorded in `API-Test-Results.xlsx`.

| ID | Method / endpoint | Preconditions and data | Steps | Expected result | Type |
|---|---|---|---|---|---|
| API-TC-001 | GET `/posts/1` | Service reachable | Send GET with `Accept: application/json` | 200; valid JSON object; `id` is 1; title/body strings and userId number | Positive |
| API-TC-002 | GET `/posts/999999` | Service reachable | Request absent post ID | 404 and no valid post is represented | Negative |
| API-TC-003 | GET `/posts?userId=1` | Service reachable | Send GET with query parameter | 200; array; returned records have userId 1 | Positive |
| API-TC-004 | POST `/posts` | Synthetic JSON body with title/body/userId | Send JSON with content-type header | 201; response contains supplied values and generated id per service contract; write is not persistent | Positive |
| API-TC-005 | POST `/posts` with missing title | Service reachable | Omit title and send body | Record actual service behavior; validate documented contract; do not assume strict validation on fixture API | Negative/contract observation |
| API-TC-006 | PUT `/posts/1` | Valid replacement body | Send PUT JSON | 200 and returned resource includes submitted fields/identity per service contract | Positive |
| API-TC-007 | DELETE `/posts/1` | Service reachable | Send DELETE | Successful status per service; no claim that shared fixture is persistently changed | Positive |
| API-TC-008 | GET unsupported route `/unknown` | Service reachable | Send GET | 404; response does not masquerade as post | Negative |

## Assertions

Assert method-specific status and content shape, required field names/types and key values. Use response-time assertions only as non-binding observations with a recorded threshold agreed for the run; public network latency is variable. Avoid asserting persistence for JSONPlaceholder write calls.

