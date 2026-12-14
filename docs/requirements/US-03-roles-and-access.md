# US-03: Roles and access

## User story

As a TaskFlow user or admin, I want access to tasks and users to depend on my role, so that regular users only see and change their own work while admins can view, edit and delete everyone's tasks and deactivate users.

## Acceptance criteria

1. **User sees only own tasks**

   **Given** a `user` who owns some tasks and another user who owns other tasks (created through the API)  
   **When** the user views their task list in the UI or calls `GET /api/tasks`  
   **Then** only tasks owned by that user are returned.

2. **Regular user cannot open another user's task**

   **Given** a regular `user` and a task owned by a different user  
   **When** the user requests that task via `GET /api/tasks/{id}`  
   **Then** the API returns 404, the same response as for a task ID that does not exist, and the task's data is not returned.

3. **Regular user cannot edit another user's task**

   **Given** a regular `user` and a task owned by a different user  
   **When** the user tries to update it via `PUT /api/tasks/{id}` or `PATCH /api/tasks/{id}/status`  
   **Then** the API returns 404 and the task is unchanged.

4. **User can edit own task**

   **Given** a `user` who owns a task  
   **When** the user updates it with valid data  
   **Then** the change is saved and returned by `GET /api/tasks/{id}`.

5. **Admin sees all tasks**

   **Given** an `admin` and tasks owned by several users  
   **When** the admin views the task list in the UI or calls `GET /api/tasks`  
   **Then** tasks from all users are returned.

6. **Admin views and edits another user's task**

   **Given** an `admin` and a task owned by a different user  
   **When** the admin requests it via `GET /api/tasks/{id}` and updates it with valid data via the UI or `PUT /api/tasks/{id}`  
   **Then** the task is returned and the change is saved.

7. **Admin lists users**

   **Given** an authenticated `admin`  
   **When** the admin calls `GET /api/users`  
   **Then** the list of users is returned.

8. **User cannot list users**

   **Given** an authenticated `user`  
   **When** the user calls `GET /api/users`  
   **Then** access is denied and the list of users is not returned.

9. **Unauthenticated requests**

   **Given** a request without a valid session  
   **When** it calls `GET /api/users` or `GET /api/tasks`  
   **Then** the API returns 401.

10. **Admin deactivates a user**

    **Given** an `admin` and an active `user` account  
    **When** the admin deactivates that user via `PATCH /api/users/{id}`  
    **Then** the user can no longer log in (US-02)  
    **And** any existing session of that user receives 401  
    **And** that user's tasks are still returned to the admin by `GET /api/tasks`.

11. **User cannot deactivate users**

    **Given** an authenticated `user`  
    **When** the user attempts to deactivate another account via `PATCH /api/users/{id}`  
    **Then** the action is rejected and the target account can still log in.

12. **Admin cannot deactivate themselves**

    **Given** an authenticated `admin`  
    **When** the admin attempts to deactivate their own account via `PATCH /api/users/{id}`  
    **Then** the action is rejected and the admin can still log in.

## Validation rules

- Roles: `user` and `admin`.
- A `user` can see and edit only tasks they own. Another user's task returns 404 to a regular user, the same as a task ID that does not exist.
- An `admin` can view, edit and delete any user's tasks (deletion in US-07).
- `GET /api/users` is admin-only.
- Deactivation uses `PATCH /api/users/{id}`, is admin-only, prevents login, and immediately invalidates the user's existing sessions. The deactivated user's tasks remain visible to admins.
- Admins cannot deactivate themselves.
- Unauthenticated or expired-session API requests return 401.
- Access rules are enforced in both the UI and the API.

## Out of scope

- Registration (US-01) and login/logout (US-02).
- Task deletion permissions (US-07).
- Creating, changing or removing roles.
- Reactivating deactivated users (deferred; out of scope for this version).
- Exact error message text and visual design (deferred).
- Detailed JSON success-response schemas (deferred to the OpenAPI contract).

## Open questions

- Can an admin change the status of another user's task via `PATCH /api/tasks/{id}/status`? (decisions.md grants view, edit and delete only.)
- What status code does a regular `user` get from `GET /api/users` and from `PATCH /api/users/{id}`?
- What status code does an admin get when attempting to deactivate their own account?
- What is the request body for `PATCH /api/users/{id}` to deactivate a user?
- Can an admin deactivate another admin?
- How is deactivation triggered in the UI?
- What does the UI show when a regular user opens another user's task (for example, by its URL)?
