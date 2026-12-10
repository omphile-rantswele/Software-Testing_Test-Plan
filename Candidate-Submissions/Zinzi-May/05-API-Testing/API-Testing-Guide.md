# API Testing Guide

## Import and prepare

1. Open Postman and select **Import**.
2. Choose `Postman-Collection.json`; confirm the collection appears.
3. Open the collection variable `baseUrl` and retain `https://jsonplaceholder.typicode.com`.
4. Confirm each request uses synthetic data only. No authorization token is needed for these public examples.
5. Run one request at a time first; inspect method, URL, headers, body, response status and response body.

## Execute and interpret

- **GET existing post:** expect 200 and a JSON object; inspect the `id`, `title`, `body` and `userId` assertions.
- **GET missing post:** expect 404; confirm no valid post is returned.
- **GET filtered posts:** expect a JSON array and verify each record has `userId` 1.
- **POST / PUT / DELETE:** run only as low-volume examples. JSONPlaceholder simulates writes, so a response does not prove persistent storage.
- Read the Tests tab for each request. Failed assertions are evidence to investigate, not automatically a product defect; check service availability, contract and response first.

## Manual request checklist

- Method and endpoint match the intended resource.
- Required headers are present; JSON requests use `Content-Type: application/json`.
- Request body is valid JSON and uses synthetic values.
- Status code matches the agreed endpoint contract.
- Response content type and JSON shape are appropriate.
- Required fields, data types and values are correct.
- Error responses do not falsely indicate success.
- Record timestamp, environment, request/response evidence and outcome in `API-Test-Results.xlsx`.

## Negative and boundary testing

Use the unknown-post and unknown-route requests as safe negative examples. For missing/invalid body fields, record the practice API's observed response and compare it with its documented behavior. JSONPlaceholder is intentionally permissive in places; do not treat permissive behavior as a defect in a different application without a requirement. Avoid malformed payloads that could affect a real service, authentication probing, load testing or real user data.

## Evidence and reporting

For each run, record API case ID, date, service/environment, request method/URL, sanitized headers/body, response status/body, assertion outcomes and any defect reference. Never include secrets. If an external service is unavailable or rate-limited, mark the case Blocked and retry only later within normal usage.

