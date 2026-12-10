# US-07: Delete task

## User story

As a task owner or admin, I want to delete a task after confirming, so that tasks that are no longer needed can be removed without deleting them by accident.

## Acceptance criteria

1. **Confirmation dialog before deletion**

   **Given** an owner viewing their task in the UI  
   **When** the owner chooses to delete it  
   **Then** a confirmation dialog is shown before the task is deleted.

2. **Owner deletes after confirming**

   **Given** the confirmation dialog is shown for the owner's task  
   **When** the owner confirms  
   **Then** the task is deleted and no longer appears in the owner's task list.

3. **Owner deletes via API**

   **Given** a user who owns a task  
   **When** the user calls `DELETE /api/tasks/{id}`  
   **Then** the task is deleted and no longer appears in `GET /api/tasks`.

4. **Admin deletes another user's task**

   **Given** an `admin` and a task owned by a different user  
   **When** the admin deletes it via the UI (confirming the dialog) or `DELETE /api/tasks/{id}`  
   **Then** the task is deleted.

5. **Non-owner user cannot delete**

   **Given** a `user` and a task owned by a different user  
   **When** the user tries to delete it via the UI or `DELETE /api/tasks/{id}`  
   **Then** the deletion is rejected and the task still exists.

## Validation rules

- Deletion in the UI requires a confirmation dialog.
- Only the task owner or an admin can delete a task.
- Rules are enforced in both the UI and the API.

## Out of scope

- Creating and editing tasks (US-05).
- Bulk deletion.
- Restoring deleted tasks.
- Exact dialog text and visual design.

## Open questions

- What happens when the user cancels the confirmation dialog? (Expected: the task is kept, but this is not stated.)
- Is the confirmation a native browser dialog or an in-page modal?
- Is deletion permanent, or a soft delete?
- Does `DELETE /api/tasks/{id}` need any confirmation, or only the UI?
- What does `GET /api/tasks/{id}` return for a deleted task?
- What does the API return when deleting an already-deleted or non-existent task?
- Is a non-owner's delete attempt reported as "forbidden" or "not found" (e.g. 403 vs 404)?
