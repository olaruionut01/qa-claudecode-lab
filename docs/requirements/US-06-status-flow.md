# US-06: Status flow

## User story

As a logged-in user, I want to move my tasks through a defined status flow, so that each task's progress is tracked consistently.

## Acceptance criteria

1. **Start a task**

   **Given** a task in To Do  
   **When** the owner changes its status to In Progress via the UI or `PATCH /api/tasks/{id}/status` with `in_progress`  
   **Then** the status becomes `in_progress`.

2. **Complete a task**

   **Given** a task in In Progress  
   **When** the owner changes its status to Done (`done`)  
   **Then** the status becomes `done`.

3. **Reopen a task**

   **Given** a task in Done  
   **When** the owner changes its status to To Do (`todo`)  
   **Then** the status becomes `todo`.

4. **Move a task back to To Do**

   **Given** a task in In Progress  
   **When** the owner changes its status to To Do (`todo`)  
   **Then** the status becomes `todo`.

5. **No jump from To Do to Done**

   **Given** a task in To Do  
   **When** the owner sends `PATCH /api/tasks/{id}/status` with `done`  
   **Then** the API returns 409 and the status stays `todo`.

6. **Other unlisted transitions are rejected**

   **Given** a task in Done, or a task in any status  
   **When** the owner requests Done to In Progress, or a change to the same status (To Do to To Do, In Progress to In Progress, Done to Done)  
   **Then** the API returns 409 and the status is unchanged.

7. **Unknown status value**

   **Given** a task in any status  
   **When** the owner sends `PATCH /api/tasks/{id}/status` with a value other than `todo`, `in_progress` or `done`  
   **Then** the API returns 422 and the status is unchanged.

8. **Status changes only through the status endpoint**

   **Given** a task in To Do  
   **When** the owner sends `PUT /api/tasks/{id}` with a different status value  
   **Then** the status stays `todo` (US-05).

9. **Regular non-owner cannot change status**

   **Given** a regular `user` and a task owned by a different user  
   **When** the user sends `PATCH /api/tasks/{id}/status`  
   **Then** the API returns 404 and the status is unchanged.

10. **Same rule in the UI**

    **Given** a task in To Do  
    **When** a direct change to Done is attempted through the UI  
    **Then** the status stays `todo`, as returned by `GET /api/tasks/{id}`.

## Validation rules

- Statuses: To Do, In Progress, Done (API values `todo`, `in_progress`, `done`).
- New tasks start as `todo`.
- Allowed transitions:
  - To Do → In Progress
  - In Progress → Done
  - Done → To Do
  - In Progress → To Do
- Every other transition is rejected with 409, including:
  - To Do → Done
  - Done → In Progress
  - Same-status transitions (To Do → To Do, In Progress → In Progress, Done → Done)
- An unknown status value returns 422.
- Status changes only through `PATCH /api/tasks/{id}/status`; `PUT /api/tasks/{id}` cannot change status.
- A regular `user` can change status only on their own tasks; another user's task returns 404 (US-03).

## Out of scope

- Creating and editing other task fields (US-05).
- Dashboard counts (US-04).
- Exact error message text and visual design (deferred).
- Detailed JSON success-response schemas (deferred to the OpenAPI contract).

## Open questions

- Can an admin change the status of another user's task? (decisions.md grants admins view, edit and delete only.)
- In the UI, are disallowed transitions hidden, disabled, or shown and then rejected, and what visible result does the user see?
