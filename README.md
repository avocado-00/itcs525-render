# Software Deployment on Render

Aye Myo Myat (Myat) — 6837919 — ITCS525

This follows the supplied lecture's small FastAPI/PostgreSQL example in a separate repository. It does not modify the calculator or Cato projects.

## 1. Run locally

Start Docker Desktop. In this project directory:

```powershell
docker compose config --quiet
docker compose up --build -d
docker compose ps
docker compose logs backend database
Invoke-RestMethod http://localhost:34242/
Invoke-RestMethod http://localhost:34242/test-db
docker compose exec backend python -m pytest -vv
```

Open http://localhost:34242/docs. Expected `/test-db`: `{"db_result":1}`. The Compose database uses classroom-only credentials; never reuse them for a hosted database. Its named volume retains local data. Do not use `down -v` if you want to keep it.

## 2. Render: manual deployment

1. Sign up/sign in to Render using GitHub. Account creation, accepting terms, and GitHub permissions are your own steps.
2. New → Postgres: name `itcs525-render-db-6837919`; database `appdb`; user `appuser`; Singapore region; PostgreSQL 16; Free plan if available. Do not select a paid plan for this exercise.
3. New → Web Service → connect `avocado-00/itcs525-render`; branch `main`; runtime Docker; Singapore; Free plan if available. Root directory blank; Dockerfile `./Dockerfile`; Docker command left blank (uses entrypoint).
4. The lecture first omits `DATABASE_URL` to observe a failed deployment. If reproducing that step, record the real log: startup fails because the variable is missing. This is expected. Do not invent a failure screenshot.
5. Copy the database's **Internal Database URL** into the web service's `DATABASE_URL` environment variable. Keep it private; do not put it in GitHub, chat, or screenshots. Database and web service must share account/region.
6. Set `APP_ENV=prod`. The container reads Render's `PORT` at runtime and binds to `0.0.0.0`. Save and deploy.
7. Visit the service URL, `/docs`, and `/test-db`. Confirm the actual response is `{"db_result":1}`. Record deployment status and production startup logs with secrets hidden.

Compose is for local development; Render builds the Dockerfile and uses its managed PostgreSQL service. It does not run this Compose stack.

## 3. Deliberately failing CI demonstration

The default project is correct (`SELECT 1`, expected result 1). To reproduce the lecture's failure deliberately:

1. Before branch protection, edit only `SELECT 1` to `SELECT 1+1` in `main.py`; leave the test expecting 1.
2. Run the container tests. Record the genuine failed assertion `2 == 1`.
3. Commit and push this demonstration to `main`. Confirm the GitHub `CI / test` job fails. With Render Auto-Deploy set to **On Commit**, it may deploy that commit despite failed CI. Verify and record the actual Render event; do not claim it without checking.
4. Restore `SELECT 1`, commit, push, and confirm both tests and `/test-db` pass again.

This is intentionally a controlled lesson, not a production practice. The fixture database in CI is temporary and uses no Render secrets.

## 4. Protect main and demonstrate a pull request

In GitHub → repository Settings → Branches → Add classic branch protection rule, pattern `main`:

- Require a pull request before merging.
- Require one approving review to reproduce the lecture's review block.
- Require status checks to pass before merging; select the check produced by job `test` after CI has run.
- Do not allow bypassing the above settings (including administrators).

Then make a small real refactor on a new branch. For example, extract the root message into `WELCOME_MESSAGE` without changing the JSON response:

```powershell
git switch -c refactors/extract-welcome-message
# Make the refactor in main.py, then:
git add main.py
git commit -m "Extract welcome message without changing API behavior"
git push -u origin refactors/extract-welcome-message
```

Open a PR into `main`. Record pending checks, then passed checks with merge still blocked awaiting review. A PR author cannot approve their own PR. A separate reviewer with write access must approve; ask your teacher/teammate through your usual channel. Do not bypass or disable the rule to simulate approval. Once approved and checks pass, merge normally and confirm Render deploys the merged main commit.

## Evidence to capture

Use your own actual results, not the lecture screenshots:

- Local Compose services, `/test-db`, and passing tests.
- Render PostgreSQL available and web service deployed.
- Public `/test-db` response and production startup log.
- Controlled failed test/CI run and the corresponding On Commit deploy event.
- Restored passing CI run.
- Main branch protection settings.
- Your PR with required checks/review, approval if obtained, and final redeployment if merged.

Hide database URLs, passwords, tokens and deploy hooks. Keep the evidence with your submission. Deployment, CI and PR links must be recorded after they actually exist.

## Dependencies and changes

```powershell
uv sync --frozen
uv export --frozen --no-dev --no-emit-project --format requirements-txt --output-file requirements.txt
```

`main.py`: two lecture endpoints and environment-based SQLModel engine. `Dockerfile`/`entrypoint.sh`: production default, development override, runtime PORT. `compose.yaml`: local PostgreSQL 16 with health check and named volume. `.github/workflows/ci.yml`: real PostgreSQL 16 integration tests on pushes and PRs. `.gitattributes`: shell scripts remain LF on Windows.

References: supplied Software Deployment on Render lecture screenshots; https://render.com/docs/docker ; https://render.com/docs/deploys ; https://render.com/docs/postgresql-creating-connecting .
