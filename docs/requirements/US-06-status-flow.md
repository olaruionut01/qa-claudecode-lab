# US-06: Status flow

## User story

As a logged-in user, I want to move my tasks through a defined status flow, so that each task's progress is tracked consistently.

## Acceptance criteria

1. **Start a task**

   **Given** a task in To Do  
   **When** the owner changes its status to In Progress via the UI or `PATCH /api/tasks/{id}/status`  
   **Then** the status becomes In Progress.

2. **Complete a task**

   **Given** a task in In Progress  
   **When** the owner changes its status to Done  
   **Then** the status becomes Done.

3. **Reopen a task**

   **Given** a task in Done  
   **When** the owner changes its status to To Do  
   **Then** the status becomes To Do.

4. **No jump from To Do to Done**

   **Given** a task in To Do  
   **When** the owner tries to change its status directly to Done via the UI or `PATCH /api/tasks/{id}/status`  
   **Then** the change is rejected and the status stays To Do.

5. **Same rules in UI and API**

   **Given** a task in To Do  
   **When** a direct change to Done is attempted through the UI and through the API  
   **Then** both reject it and the status stays To Do.

## Validation rules

- Statuses: To Do, In Progress, Done.
- Allowed transitions (stated in overview.md):
  - To Do → In Progress
  - In Progress → Done
  - Done → To Do
- Forbidden transition (stated in overview.md):
  - To Do → Done
- No other transitions are defined yet. In Progress → To Do, Done → In Progress, changes to the same status, and invalid status values are open questions (see below). They are neither allowed nor forbidden by this story.
- Users can change status only on their own tasks (US-03).

## Out of scope

- Creating and editing other task fields (US-05).
- Dashboard counts (US-04).
- Exact error message text and visual design.

## Open questions

- Is In Progress → To Do allowed?
- Is Done → In Progress allowed?
- What happens when the new status equals the current status (To Do → To Do, In Progress → In Progress, Done → Done)?
- What happens when an invalid or unknown status value is sent?
- What is the initial status of a new task?
- Can status also be changed through `PUT /api/tasks/{id}`, and are the same transition rules applied there?
- What does the API return for a rejected transition (status code, body)?
- In the UI, are disallowed transitions hidden, disabled, or shown and then rejected?
