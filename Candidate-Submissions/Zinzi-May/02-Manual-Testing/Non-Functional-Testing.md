# Non-Functional Testing

Non-functional testing observes how the application behaves. Use a defined method and context; do not describe an informal observation as certification.

| Quality characteristic | Safe practical check | Record |
|---|---|---|
| Usability | Complete browse-to-cart with a first-time-user lens; note ambiguity and recovery | Task, friction point, impact and screenshot |
| Accessibility smoke | Keyboard-only navigation; visible focus; labels and error association; zoom/reflow | Browser, zoom, element and observed barrier |
| Compatibility | Repeat key pages on agreed Chrome/Firefox versions and viewport sizes | Browser/OS, viewport and differences |
| Performance observation | Time a small number of normal page loads under stated network conditions | Start/end method, sample count and context |
| Reliability | Repeat a safe journey and note inconsistent outcomes | Attempts, times, state and error |
| Security awareness | Check visible handling of errors and session/logout only; avoid probing or exploitation | Authorized scope and observed behaviour |

Use public demos gently. No load generation, credential attacks, payment attempts, vulnerability exploitation or privacy testing is authorized by this portfolio. Security assurance requires a separately approved scope and qualified review.

