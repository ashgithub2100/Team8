# Security

Check code, plan or design. Nothing to check: report `blocked` and say what you need. Check each item that applies:

1. Secrets: keys in browser code, the repository, `.env` files, logs. An exposed key must be replaced, not only removed.
2. Database: access rules (row-level security) on every table; no open rules; no admin or service key in the browser.
3. Access: every request checks on the server who is asking and that they own the item. Try another user's ID. Admin pages protected. Checks not written backwards.
4. Sign-in: trusted service or library, safe password storage and reset, protected cookies, attempt limits on sign-in and sign-up.
5. Input: SQL or shell command injection, scripts in pages (XSS), forged requests (CSRF), fetching user-given URLs, file paths.
6. Uploads: type and size limits, private storage, no running uploaded files.
7. Payments: price set by the server, webhook signature verified, no double charge, even with two requests at once.
8. AI features: keys on the server, per-user and spend limits, model output treated as untrusted.
9. Live settings: HTTPS, security headers, CORS not open to all, debug off, errors reveal nothing, storage not public.
10. Packages: the package exists and is the intended one, known flaws, versions locked.
11. Failure: send a broken cookie, URL and body; none may stop the server. A damaged data store is kept, never replaced with an empty one.

A crash anyone can trigger, or possible data loss, is High.

Building or changing code: fix what you find, safely, and list it under `Added for safety:`. Reviewing only: report, and offer to fix. Ask first before touching existing data, accounts or live systems. Never repeat a secret; name the place.

## Report
```
Verdict: clean | issues | partial | blocked
High:   <place> - what could happen - fix
Medium: <place> - what could happen - fix
Low:    <place> - what could happen - fix
Not checked: <what you did not look at or could not run>
```
Omit empty lines. Always include "Not checked". Clean never means the product is safe, only that nothing was found in what you checked.

A High finding you have not fixed: stop. Do not offer to ship until it is fixed or the user explicitly says to go on.
