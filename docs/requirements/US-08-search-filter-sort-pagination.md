# US-08: Search, filter, sort and pagination

## User story

As a logged-in user, I want to search, filter, sort and page through my tasks, so that I can quickly find the tasks I need.

## Acceptance criteria

1. **Search by title**

   **Given** tasks (created through the API) where some titles contain a search term in any letter case and others do not  
   **When** the user searches for that term in the UI or calls `GET /api/tasks?q=<term>`  
   **Then** only tasks whose title contains the term are returned, ignoring case and including partial matches (for example, `port` matches "Monthly Report")  
   **And** a task whose description, but not title, contains the term is not returned.

2. **Filter by status**

   **Given** tasks in To Do, In Progress and Done  
   **When** the user filters by one status, or calls `GET /api/tasks?status=<status>` with `todo`, `in_progress` or `done`  
   **Then** only tasks with that status are returned.

3. **Filter by priority**

   **Given** tasks with Low, Medium and High priority  
   **When** the user filters by one priority, or calls `GET /api/tasks?priority=<priority>` with `low`, `medium` or `high`  
   **Then** only tasks with that priority are returned.

4. **Search and filters combined**

   **Given** tasks with varied titles, statuses and priorities  
   **When** the user combines a search term, a status and a priority  
   **Then** only tasks matching all of them are returned.

5. **Sort by due date**

   **Given** tasks with different due dates, tasks with the same due date, and tasks without a due date  
   **When** the user views the task list or calls `GET /api/tasks`  
   **Then** tasks are ordered by due date ascending, tasks without a due date appear last, and tasks with the same due date are ordered by task ID.

6. **10 tasks per page**

   **Given** a user with 11 matching tasks  
   **When** the user views the first page, or calls `GET /api/tasks?page=1`  
   **Then** exactly 10 tasks are returned, and the response includes `page` = 1, `per_page` = 10 and `total` = 11  
   **And** `page=2` returns the remaining 1 task.

7. **Exactly one full page**

   **Given** a user with exactly 10 matching tasks  
   **When** the user views the task list, or calls `GET /api/tasks?page=1` and then `page=2`  
   **Then** all 10 tasks are returned on page 1  
   **And** page 2 returns an empty item list.

8. **Page past the end**

   **Given** a user with matching tasks  
   **When** the user calls `GET /api/tasks` with a page number past the last page  
   **Then** an empty item list is returned.

9. **Invalid parameters**

   **Given** a logged-in user  
   **When** `GET /api/tasks` is called with an invalid `page` (for example `0` or `abc`), or a `status` or `priority` value that is not one of the allowed API values  
   **Then** the API returns 422.

10. **No matching tasks**

    **Given** no tasks match the search or filters  
    **When** the user calls `GET /api/tasks` with them  
    **Then** an empty item list is returned.

11. **Results respect role**

    **Given** tasks owned by several users that match the search or filter  
    **When** a regular `user` searches or filters  
    **Then** only the user's own tasks are returned (US-03)  
    **And** an `admin` with the same search or filter receives matching tasks from all users.

## Validation rules

- Text search applies to the task title only, as a case-insensitive partial match.
- Filters: status (API values `todo`, `in_progress`, `done`) and priority (API values `low`, `medium`, `high`).
- Search and filters combine with AND.
- Sorting: by due date ascending; tasks without a due date appear last; task ID breaks ties.
- Page size: 10 tasks per page. The first page is 1. A page past the end returns an empty item list.
- Invalid `page`, `status` or `priority` values return 422.
- Responses include `page`, `per_page` and `total`.
- API: `GET /api/tasks?q=&status=&priority=&page=`.

## Out of scope

- Creating, editing and deleting tasks (US-05, US-07).
- Dashboard (US-04).
- Visual design of the list and controls (deferred).
- Exact empty-state UI copy when no tasks match (deferred).
- Detailed JSON success-response schemas beyond `page`, `per_page` and `total` (deferred to the OpenAPI contract).

## Open questions

- When tasks have the same due date, is the task ID tie-break ascending or descending?
- How do the UI's pagination controls behave (for example, is a next-page control shown when there are exactly 10 tasks)?
