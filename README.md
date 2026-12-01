# CodeAlpha Task 3 — Secure Coding Review

## Contents
- `sample_app_vulnerable.py`: intentionally insecure code for static review only.
- `sample_app_secure.py`: illustrative remediation.
- `security_review_report.md`: findings, severity, evidence, and remediation.
- `requirements.txt`: Flask dependency.

## Important safety note
The vulnerable sample is for offline code review only. Do not run it on a public
interface or deploy it. The secure sample is illustrative, not production-ready.

## Review workflow
1. Read the vulnerable source and identify untrusted input flows.
2. Compare the SQL construction and password handling with the secure sample.
3. Read the report and map each finding to its remediation.
4. Discuss additional production controls in the report checklist.

## Optional static analysis
```bash
python -m pip install -r requirements.txt
python -m pip install bandit
bandit -r .
```
Review tool output manually; static analysis can miss issues and report false positives.
