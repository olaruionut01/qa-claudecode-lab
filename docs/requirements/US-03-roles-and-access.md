# US-03: Roles and access

## User story

As a TaskFlow user or admin, I want access to tasks and users to depend on my role, so that regular users only see and change their own work while admins can oversee everyone.

## Acceptance criteria

1. **User sees only own tasks**

   **Given** a `user` who owns some tasks and another user who owns other tasks  
   **When** the user views their task list in the UI or calls `GET /api/tasks`  
   **Then** only tasks owned by that user are returned.

2. **User cannot open another user's task by ID**

   **Given** a `user` and a task owned by a different user  
   **When** the user requests that task by ID in the UI or via `GET /api/tasks/{id}`  
   **Then** access is denied and the task's data is not returned.

3. **User cannot edit another user's task**

   **Given** a `user` and a task owned by a different user  
   **When** the user tries to update it via the UI or `PUT /api/tasks/{id}` or `PATCH /api/tasks/{id}/status`  
   **Then** the change is rejected and the task is unchanged.

4. **User can edit own task**

   **Given** a `user` who owns a task  
   **When** the user updates it with valid data  
   **Then** the change is saved.

5. **Admin sees all tasks**

   **Given** an `admin` and tasks owned by several users  
   **When** the admin views the task list in the UI or calls `GET /api/tasks`  
   **Then** tasks from all users are returned.

6. **Admin lists users**

   **Given** an authenticated `admin`  
   **When** the admin calls `GET /api/users`  
   **Then** the list of users is returned.

7. **User cannot list users**

   **Given** an authenticated `user`  
   **When** the user calls `GET /api/users`  
   **Then** access is denied and the list of users is not returned.

8. **Admin deactivates a user**

   **Given** an `admin` and an active `user` account  
   **When** the admin deactivates that user  
   **Then** the account is marked as deactivated.

9. **User cannot deactivate users**

   **Given** an authenticated `user`  
   **When** the user attempts to deactivate another account  
   **Then** the action is rejected and the account stays active.

## Validation rules

- Roles: `user` and `admin`.
- A `user` can see and edit only tasks they own.
- An `admin` can see all tasks and can deactivate users.
- `GET /api/users` is admin-only.
- Access rules are enforced in both the UI and the API.

## Out of scope

- Registration (US-01) and login/logout (US-02).
- Task deletion permissions (US-07).
- Creating, changing or removing roles.
- Exact error message text and visual design.

## Open questions

- Is denied access to another user's task reported as "forbidden" or "not found" (e.g. 403 vs 404)?
- Can an admin edit or change the status of tasks owned by other users, or only see them?
- What happens to a deactivated user: blocked at login, current session ended, tasks kept or hidden?
- Can a deactivated user be reactivated, and by whom?
- Can an admin deactivate their own account or another admin?
- How is deactivation triggered in the UI and API (no endpoint is listed in the overview)?
- What does `GET /api/users` return for an unauthenticated request?
- What status code and UI behaviour does a `user` get when denied access to `GET /api/users`, or to another user's task (edit, status change)?
- Where can a tester observe that an account is deactivated (for example a field in `GET /api/users`, a UI label, refused login)?
