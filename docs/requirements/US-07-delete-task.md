# US-07: Delete task

## User story

As a task owner or admin, I want to delete a task after confirming, so that tasks that are no longer needed can be removed without deleting them by accident.

## Acceptance criteria

1. **Confirmation modal before deletion**

   **Given** an owner viewing their task in the UI  
   **When** the owner chooses to delete it  
   **Then** an in-page confirmation modal with confirm and cancel actions is shown, and the task is not yet deleted.

2. **Cancel keeps the task**

   **Given** the confirmation modal is shown for the owner's task  
   **When** the owner cancels  
   **Then** the task is unchanged and still returned by `GET /api/tasks/{id}`.

3. **Owner deletes after confirming**

   **Given** the confirmation modal is shown for the owner's task  
   **When** the owner confirms  
   **Then** the task is deleted: it no longer appears in the owner's task list, and `GET /api/tasks/{id}` returns 404.

4. **Owner deletes via API**

   **Given** a user who owns a task  
   **When** the user calls `DELETE /api/tasks/{id}`  
   **Then** the task is deleted: it no longer appears in `GET /api/tasks`, and `GET /api/tasks/{id}` returns 404.

5. **Admin deletes another user's task**

   **Given** an `admin` and a task owned by a different user  
   **When** the admin deletes it via the UI (confirming the modal) or `DELETE /api/tasks/{id}`  
   **Then** the task is deleted and `GET /api/tasks/{id}` returns 404.

6. **Regular non-owner cannot delete**

   **Given** a regular `user` and a task owned by a different user  
   **When** the user calls `DELETE /api/tasks/{id}`  
   **Then** the API returns 404 and the task still exists for its owner.

7. **Nonexistent or already deleted task**

   **Given** a task ID that does not exist or has already been deleted  
   **When** an authenticated user calls `DELETE /api/tasks/{id}`  
   **Then** the API returns 404.

8. **Unauthenticated delete**

   **Given** a request without a valid session  
   **When** it calls `DELETE /api/tasks/{id}`  
   **Then** the API returns 401 and the task still exists.

## Validation rules

- Deletion in the UI requires confirmation in an in-page modal with confirm and cancel actions; cancelling leaves the task unchanged.
- Only the task owner or an admin can delete a task. Another user's task returns 404 to a regular user, the same as a task ID that does not exist (US-03).
- Deletion is permanent; after deletion, `GET /api/tasks/{id}` returns 404.
- Unauthenticated API requests return 401.
- Rules are enforced in both the UI and the API.

## Out of scope

- Creating and editing tasks (US-05).
- Bulk deletion.
- Restoring deleted tasks (deletion is permanent).
- Exact modal text and visual design (deferred).
- Detailed JSON success-response schemas (deferred to the OpenAPI contract).

## Open questions

- Does `DELETE /api/tasks/{id}` need any confirmation, or only the UI?
