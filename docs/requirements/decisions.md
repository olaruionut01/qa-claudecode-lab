# TaskFlow product decisions

Source of truth for updating the user stories. Format: `Question → Decision → Stories affected`.

## Accepted

- Does the API reveal whether another user's task or a nonexistent task ID exists? → Access to another user's task and access to a nonexistent task ID both return API 404, so the API does not reveal whether the task exists → US-03, US-07
- Which status codes do API errors return? → API validation errors return 422; unauthenticated or expired-session API requests return 401; duplicate email returns 409 → US-01, US-02, US-03, US-05, US-06, US-07, US-08
- What is the first page number, and what are the API status values? → The first page is 1; API status values are `todo`, `in_progress`, and `done` → US-06, US-08
- What is a new task's initial status, and which transitions beyond the overview are allowed? → New tasks start as `todo`; In Progress to To Do is allowed; every other unlisted transition, including same-status transitions, is rejected → US-05, US-06
- Is the due date required, and can an edit set a past due date? → Due date is optional; an edit may set a due date in the past → US-04, US-05
- When is a task overdue? → A task is overdue when its due date is before today and its status is not `done` → US-04
- What are the registration rules for password confirmation, email uniqueness, role and automatic login? → Registration requires matching password confirmation; email uniqueness is case-insensitive; a new account always has the `user` role and is not logged in automatically → US-01
- When does lockout occur, what resets the counter, and how long does it last? → Lockout occurs after five consecutive failed attempts on an existing account; successful login resets the counter; default duration is 300 seconds, configured by `LOCKOUT_SECONDS`, and tests may set it to 2 seconds → US-02
- Is deletion permanent, and what does cancelling the confirmation do? → Deletion is permanent; cancelling the confirmation dialog leaves the task unchanged → US-07
- What can admins do with other users' tasks? → Admins can view, edit, and delete any user's tasks → US-03, US-05, US-06, US-07
- How is a user deactivated, and what does it prevent? → User deactivation uses `PATCH /api/users/{id}` and prevents that user from logging in → US-02, US-03

## Changed or clarified

- Is password confirmation a separate API field? → Password confirmation is required in the registration UI but is not a separate API field; the API accepts the password once → US-01
- Does the duplicate-email response reveal that the email is registered? → Duplicate-email responses use 409 even though this reveals that the email is registered; this tradeoff is accepted for this learning project → US-01
- How are failed login attempts counted, and how does lockout behave? → Failed login attempts are counted per account; attempts for unknown emails do not lock an account; lockout applies to admins and regular users; the correct password is still denied during lockout; the same generic login error is used for bad credentials and lockout; login succeeds at the exact lockout expiry → US-02
- What are the email format, length and whitespace rules? → Email uses a standard format validator and has a 254-character maximum; trim surrounding spaces from email, display name, and task title before validation; whitespace-only required values are invalid; preserve passwords exactly as entered → US-01, US-05
- What are the session cookie's name, attributes and lifetime? → Session cookie is named `taskflow_session`, uses `HttpOnly` and `SameSite=Lax`, uses `Secure` in production, and expires after 30 minutes of inactivity → US-02
- How are the dashboard's most recent tasks chosen, and whose tasks does it cover? → “Most recent” dashboard tasks are ordered by creation time, newest first; show up to five; a regular user's dashboard covers their own tasks and an admin's dashboard covers all tasks; show available tasks when there are fewer than five → US-04
- Which task fields are optional, what are the defaults and API priority values, and can status be set on create or edit? → Description is optional; default priority is `Medium`; API priority values are `low`, `medium`, and `high`; task status cannot be set during create or edit and changes only through the status endpoint → US-05, US-06, US-08
- What does `PUT /api/tasks/{id}` replace, and can it change status? → `PUT /api/tasks/{id}` replaces editable task fields and cannot change status; status changes use `PATCH /api/tasks/{id}/status` → US-05, US-06
- What does the API return for an invalid transition or an unknown status value? → Invalid status transitions return 409; an unknown status value returns 422 → US-06
- How do search, filters and sorting work? → Search is a case-insensitive partial match on title only; search and filters combine with AND; results sort by due date ascending, tasks without a due date appear last, and task ID breaks ties → US-08
- How does pagination behave, and what does the response include? → Pagination returns 10 items per page; a page past the end returns an empty item list; invalid page, status, or priority values return 422; responses include `page`, `per_page`, and `total` → US-08
- What does the API return for a failed or locked-account login? → Failed-credential and locked-account login attempts return API 401 and use the same generic error → US-02
- What does the UI show after a failed login? → After a failed login, the UI stays on `/login`, displays the generic error, and keeps the email field filled → US-02
- Do failed attempts during an active lockout extend it? → Failed attempts made during an active lockout do not extend the lockout → US-02
- How is the session inactivity timeout configured? → Session inactivity timeout uses `SESSION_IDLE_SECONDS`, defaults to 1800 seconds, and can be set to 2 seconds in tests → US-02
- What else happens when a user is deactivated? → Deactivation immediately invalidates existing sessions; tasks remain visible to admins; admins cannot deactivate themselves; reactivation is out of scope → US-02, US-03
- What is the delete confirmation, and what does fetching a deleted task return? → The delete confirmation is an in-page modal with confirm and cancel actions; after deletion, fetching the task by ID returns 404 → US-07
- How is test data created, and what does the reset endpoint seed? → Tests create task data through the API; `/api/test/reset` seeds the admin and two regular users but no tasks → overview.md, US-03, US-04, US-08
- Where are testability requirements tracked when they do not belong to a user story? → Testability requirements that do not belong to a user story, including `/health` and the test-only reset endpoint, remain tracked as technical requirements with their own IDs rather than being forced into a user story → overview.md

## Deferred

- Is reactivating deactivated users in scope? → Reactivating deactivated users is out of scope for this version → US-03
- Are visual design and non-security UI message wording product requirements? → Exact visual design and wording of non-security UI messages are not product requirements; messages only need to be observable and consistent with the API/UI behavior → US-01, US-02, US-03, US-04, US-05, US-06, US-07, US-08
- When are detailed JSON success-response schemas defined? → Detailed JSON success-response schemas will be defined in the OpenAPI contract before API implementation → US-01, US-02, US-03, US-05, US-06, US-07, US-08
- When are the exact `data-testid` names agreed? → The exact `data-testid` names will be agreed before UI automation begins → overview.md, US-01, US-02, US-03, US-04, US-05, US-06, US-07, US-08
- How are Unicode and emoji length edge cases handled? → Unicode and emoji length edge cases are deferred; current boundary tests use the stated character limits with ordinary ASCII inputs → US-01, US-05
- What happens when logging out after the session has already expired? → Logging out after the session has already expired is out of scope → US-02
- Is a separate dashboard API endpoint required? → A separate dashboard API endpoint is not required → US-04
- What is shown when no tasks match? → Exact empty-state UI copy when no tasks match is out of scope; the API returns an empty item list → US-08
