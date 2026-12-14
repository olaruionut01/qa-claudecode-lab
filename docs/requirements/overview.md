> decisions.md overrides this file where they differ.

TaskFlow is a single FastAPI process with two faces: HTML pages for people and a JSON API under /api. Both call the same service layer, so a rule broken in one place shows up in both UI and API tests.

Features and rules:
| Area | Behaviour | Good QA material for |
|---|---|---|
| Registration | Email, display name, password + confirm. Email unique and valid; password 8 to 64 chars with a letter and a digit; name 2 to 50 chars. | Boundary, negative, duplicate data |
| Login / logout | Session cookie; generic error on bad credentials; 5 failed attempts lock the account for 5 minutes. | Auth, security basics, state |
| Roles | `user` sees and edits only own tasks. `admin` sees all tasks, can deactivate users. | Authorization, access control (UI + API) |
| Dashboard | Counts per status, 5 most recent tasks, overdue badge. | Data consistency checks |
| Tasks | Title (3 to 100 chars, required), description (max 1000), priority (Low/Medium/High), due date (optional; cannot be in the past on create; may be in the past on edit), status. | CRUD, form validation, dates |
| Status flow | To Do → In Progress → Done; Done can reopen to To Do; no jump from To Do straight to Done. | State transitions |
| Delete | Confirmation dialog; owner or admin only. | Dialogs, authorization |
| Search and filter | Text search on title, filter by status and priority, sort by due date; 10 per page. | Combinatorial and pagination tests |


API (JSON)
POST /api/auth/register · POST /api/auth/login · POST /api/auth/logout · GET /api/tasks?q=&status=&priority=&page= · POST /api/tasks · GET/PUT/DELETE /api/tasks/{id} · PATCH /api/tasks/{id}/status · GET /api/users (admin) · PATCH /api/users/{id} (admin, deactivate user) · GET /health. The OpenAPI spec at /docs is the contract for API tests.
Built-in testability
• Stable data-testid attributes on interactive elements, agreed with the test framework (a real dev/QA collaboration practice).
• NFR-01 Health endpoint: GET /health.
• NFR-02 Test-only reset: a POST /api/test/reset endpoint that wipes the database and seeds the admin and two regular users, but no tasks (tests create task data through the API). It exists only when APP_ENV=test, and a test checks it is absent otherwise.
• Seed users (one admin, two regular users) with passwords from .env, never committed.
• Bug switchboard (confirmed): an APP_BUGS setting that turns on known, realistic defects (for example an off-by-one in title length, a filter that ignores priority, a user who can open another user's task by ID). It gives you real failures to investigate and real bugs to report as GitHub Issues. The answer key lives in a git-ignored file.