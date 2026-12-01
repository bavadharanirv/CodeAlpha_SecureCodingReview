# Secure Coding Review Report

**Project:** CodeAlpha Task 3 — Secure Coding Review  
**Language/framework:** Python / Flask / SQLite  
**Scope:** The intentionally vulnerable training sample in `sample_app_vulnerable.py`
and the illustrative remediation in `sample_app_secure.py`.

## Executive summary
The training sample demonstrates common application security weaknesses.
The most significant issue is SQL injection caused by concatenating request data
into a SQL statement. The sample also stores/compares plaintext passwords and
enables Flask debug mode. The secure example demonstrates parameterized queries,
password-hash verification, input bounds, generic login errors, and disabled debug mode.

## Findings

| ID | Finding | Severity | Evidence | Recommendation |
|---|---|---|---|---|
| F-01 | SQL injection | High | `/user` concatenates `name` into SQL | Use parameterized SQL; never build query strings from untrusted input |
| F-02 | Plaintext password storage/comparison | High | `/login` compares submitted password directly with DB value | Store salted password hashes using a password-hashing function such as Werkzeug's `generate_password_hash`; verify with `check_password_hash` |
| F-03 | Debug mode enabled | Medium | `app.run(debug=True)` | Disable debug mode outside local development; use a production WSGI server |
| F-04 | Missing input validation/size limits | Medium | Request values are accepted without bounds | Validate type, presence, and maximum length; reject malformed input |
| F-05 | Login response design | Low | Authentication result is the only response detail in sample; future detailed errors could leak account state | Return generic authentication errors and add rate limiting/monitoring |

## Remediation details
1. Replace SQL string concatenation with placeholders and parameter tuples.
2. Migrate stored passwords to unique salted hashes; never store recoverable plaintext passwords.
3. Disable debug mode and keep secrets/configuration outside source control.
4. Validate all untrusted input and enforce request-size limits.
5. Add rate limiting, secure session-cookie settings, CSRF protection for cookie-authenticated state changes,
   dependency updates, logging, and security tests before production deployment.

## Verification checklist
- [ ] SQL statements use bound parameters.
- [ ] Passwords are stored as salted hashes.
- [ ] Debug mode is disabled.
- [ ] Input validation and request-size limits are present.
- [ ] Authentication errors do not disclose account existence.
- [ ] Rate limiting, session controls, CSRF protection, and logging are reviewed.

## Limitations
This is a focused educational manual review, not a full penetration test or formal audit.
No real user data, production system, or external target was tested.
