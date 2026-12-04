# Preparation checks — 4 December 2026

- Python source compilation: passed.
- Shell syntax check: passed.
- Entrypoint command test: passed for dev/prod, 0.0.0.0 and runtime PORT.
- Dependency lock and exported requirements generated with uv.
- Supplemental API smoke check using temporary SQLite: 2 tests passed. This is not evidence of PostgreSQL connectivity.

Pending real environment evidence: Docker build/Compose, PostgreSQL integration tests, GitHub CI, Render deployment, deliberate failure demonstration, branch protection and PR approval. Docker and PostgreSQL executables are unavailable in the preparation environment. Do not submit this checklist as proof that the pending steps succeeded.
