# Positive and Negative Testing

**Positive testing** supplies valid inputs and expects the intended successful path. **Negative testing** supplies invalid, missing, inconsistent or unexpected inputs and checks safe, understandable handling. Both are necessary.

| Feature | Positive example | Negative / boundary example |
|---|---|---|
| Registration | Valid synthetic name/email/password | Missing required field; malformed email; duplicate account |
| Login | Correct credentials | Wrong password; blank email; malformed email |
| Search | Existing exact/partial term | No-match term; whitespace-only term; case variation |
| Product | Available item with valid quantity | Unavailable item; quantity below minimum or at agreed maximum |
| Cart | Add one item and update valid quantity | Zero/negative/non-numeric quantity if editable |
| Checkout | Valid synthetic required fields | Missing address/postcode; malformed email; invalid phone |
| Error handling | Retry after temporary safe error | Invalid URL; rejected form; service unavailable state |

Define expected outcomes before execution. For boundaries, obtain the true rule and test just below, at and just above it. If the limit is unknown, record the case as awaiting clarification rather than asserting an arbitrary limit. Negative cases must not expose sensitive information or cause harmful/irreversible operations.

