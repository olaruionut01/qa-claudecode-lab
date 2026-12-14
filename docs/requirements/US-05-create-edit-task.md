# US-05: Create and edit task

## User story

As a logged-in user, I want to create and edit tasks with a title, description, priority and due date, so that I can track my work.

## Acceptance criteria

1. **Create a valid task**

   **Given** a logged-in user  
   **When** the user submits a task with a title of 3 to 100 characters, a description of up to 1000 characters, priority `low`, `medium` or `high`, and a due date of today or later, via the UI or `POST /api/tasks`  
   **Then** the task is created with status `todo` and can be retrieved via `GET /api/tasks/{id}`.

2. **Optional fields and defaults**

   **Given** a logged-in user  
   **When** the user creates a task with a valid title and no description, no priority and no due date  
   **Then** the task is created with priority `medium`, no description, no due date and status `todo`.

3. **Title is required**

   **Given** a logged-in user  
   **When** the user submits a task with no title, an empty title, or a title of only spaces  
   **Then** `POST /api/tasks` returns 422 and no task is created.

4. **Title length boundaries**

   **Given** otherwise valid task data  
   **When** the title is 2 or 101 characters long after surrounding spaces are trimmed  
   **Then** `POST /api/tasks` returns 422 and no task is created  
   **And** titles of exactly 3 and exactly 100 characters (after trimming) are accepted.

5. **Description length boundary**

   **Given** otherwise valid task data  
   **When** the description is 1001 characters long  
   **Then** `POST /api/tasks` returns 422 and no task is created  
   **And** a description of exactly 1000 characters is accepted.

6. **Priority values**

   **Given** otherwise valid task data  
   **When** the priority is `low`, `medium` or `high`  
   **Then** the task is created  
   **And** any other priority value returns 422 and no task is created.

7. **Due date not in the past on create**

   **Given** otherwise valid task data  
   **When** the due date is yesterday  
   **Then** `POST /api/tasks` returns 422 and no task is created  
   **And** a due date of today or later, or no due date, is accepted.

8. **Edit own task**

   **Given** a user who owns a task  
   **When** the user changes its editable fields to valid values via the UI or `PUT /api/tasks/{id}`  
   **Then** the changes are saved and returned by `GET /api/tasks/{id}`  
   **And** the task's status is unchanged.

9. **Edit may set a past due date**

   **Given** a user who owns a task  
   **When** the user edits its due date to yesterday  
   **Then** the change is saved.

10. **Edit applies field rules**

    **Given** a user who owns a task  
    **When** the user edits it with a title of 2 or 101 characters (after trimming), a title of only spaces, a description of 1001 characters, or an invalid priority  
    **Then** `PUT /api/tasks/{id}` returns 422 and the task is unchanged.

11. **Status cannot be changed by edit**

    **Given** a user who owns a task in status `todo`  
    **When** the user sends `PUT /api/tasks/{id}` with a different status value  
    **Then** the task's status is still `todo` (status changes only through `PATCH /api/tasks/{id}/status`, US-06).

12. **Admin edits any task**

    **Given** an `admin` and a task owned by a different user  
    **When** the admin edits it with valid values via the UI or `PUT /api/tasks/{id}`  
    **Then** the changes are saved.

13. **Regular non-owner cannot edit**

    **Given** a regular `user` and a task owned by a different user  
    **When** the user sends `PUT /api/tasks/{id}`  
    **Then** the API returns 404 and the task is unchanged.

14. **Same rules in UI and API**

    **Given** the same invalid task data  
    **When** it is submitted through the HTML form and through the API  
    **Then** no task is created (or, for an edit, the task is unchanged) by either, and the API returns 422.

## Validation rules

- Title: required, 3 to 100 characters after trimming surrounding spaces; a title of only spaces is invalid.
- Description: optional, maximum 1000 characters.
- Priority: Low, Medium or High (API values `low`, `medium`, `high`); default `medium`.
- Due date: optional; must not be in the past when the task is created; an edit may set a past due date.
- Status: new tasks start as `todo`. Status cannot be set during create or edit; it changes only through `PATCH /api/tasks/{id}/status` (US-06).
- `PUT /api/tasks/{id}` replaces the editable task fields and cannot change status.
- A `user` can edit only their own tasks; an `admin` can edit any task. Another user's task returns 404 to a regular user (US-03).
- API validation errors return 422; unauthenticated requests return 401.

## Out of scope

- Status transitions (US-06).
- Deleting tasks (US-07).
- Search, filter, sort and pagination (US-08).
- Exact error message text and visual design (deferred).
- Detailed JSON success-response schemas (deferred to the OpenAPI contract).
- Unicode and emoji length edge cases (deferred).

## Open questions

- Which timezone defines "today" for the due date check?
- What visible result does the task form show on a validation failure?
- If a create or edit request includes a status field, is the field ignored or rejected with 422?
- Are API priority values case-sensitive (for example, is `Low` or `HIGH` rejected)?
- In `PUT /api/tasks/{id}`, are omitted optional fields (description, due date, priority) cleared, reset to defaults, or rejected?

**Deferred (see decisions.md):**

- How is title length counted for Unicode and emoji characters?
