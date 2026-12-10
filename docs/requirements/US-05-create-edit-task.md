# US-05: Create and edit task

## User story

As a logged-in user, I want to create and edit tasks with a title, description, priority, due date and status, so that I can track my work.

## Acceptance criteria

1. **Create a valid task**

   **Given** a logged-in user  
   **When** the user submits a task with a 3 to 100 character title, a description of up to 1000 characters, priority Low, Medium or High, and a due date that is not in the past, via the UI or `POST /api/tasks`  
   **Then** the task is created and can be retrieved via `GET /api/tasks/{id}`.

2. **Title is required**

   **Given** a logged-in user  
   **When** the user submits a task with no title  
   **Then** the task is not created.

3. **Title length boundaries**

   **Given** otherwise valid task data  
   **When** the title is 2 or 101 characters long  
   **Then** the task is not created  
   **And** titles of exactly 3 and exactly 100 characters are accepted.

4. **Description length boundary**

   **Given** otherwise valid task data  
   **When** the description is 1001 characters long  
   **Then** the task is not created  
   **And** a description of exactly 1000 characters is accepted.

5. **Priority values**

   **Given** otherwise valid task data  
   **When** the priority is Low, Medium or High  
   **Then** the task is created  
   **And** any other priority value is rejected.

6. **Due date not in the past on create**

   **Given** otherwise valid task data  
   **When** the due date is yesterday  
   **Then** the task is not created  
   **And** a due date of today or later is accepted.

7. **Edit own task**

   **Given** a user who owns a task  
   **When** the user changes its fields to valid values via the UI or `PUT /api/tasks/{id}`  
   **Then** the changes are saved and returned by `GET /api/tasks/{id}`.

8. **Edit applies field rules**

   **Given** a user who owns a task  
   **When** the user edits it with a title of 2 or 101 characters, a description of 1001 characters, or an invalid priority  
   **Then** the edit is rejected and the task is unchanged.

9. **Same rules in UI and API**

   **Given** the same invalid task data  
   **When** it is submitted through the HTML form and through the API  
   **Then** both reject it, and no task is created (or, for an edit, the task is unchanged).

## Validation rules

- Title: required, 3 to 100 characters.
- Description: maximum 1000 characters.
- Priority: one of Low, Medium, High.
- Due date: must not be in the past when the task is created.
- Status: one of To Do, In Progress, Done (transitions in US-06).
- Users can edit only their own tasks (US-03).

## Out of scope

- Status transitions (US-06).
- Deleting tasks (US-07).
- Search, filter, sort and pagination (US-08).
- Exact error message text and visual design.

## Open questions

- Is a due date required, or optional? Is a description required, or optional?
- Can the due date be set to a past date when editing?
- Which timezone defines "today" for the due date check?
- What are the default priority and initial status for a new task? Can status be set on create?
- Is whitespace trimmed before checking title length? Is a whitespace-only title valid?
- Does `PUT /api/tasks/{id}` replace the whole task or accept partial updates?
- What does the API return for each validation failure (status codes, body)?
- Are priority values case-sensitive (for example "low" or "HIGH")? Is a missing priority rejected or defaulted?
- How is title length counted for Unicode and emoji characters?
