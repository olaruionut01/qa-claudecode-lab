# US-08: Search, filter, sort and pagination

## User story

As a logged-in user, I want to search, filter, sort and page through my tasks, so that I can quickly find the tasks I need.

## Acceptance criteria

1. **Search by title**

   **Given** tasks where some titles contain a search term and others do not  
   **When** the user searches for that term in the UI or calls `GET /api/tasks?q=<term>`  
   **Then** only tasks whose title contains the term are returned.

2. **Filter by status**

   **Given** tasks in To Do, In Progress and Done  
   **When** the user filters by one status, or calls `GET /api/tasks?status=<status>`  
   **Then** only tasks with that status are returned.

3. **Filter by priority**

   **Given** tasks with Low, Medium and High priority  
   **When** the user filters by one priority, or calls `GET /api/tasks?priority=<priority>`  
   **Then** only tasks with that priority are returned.

4. **Sort by due date**

   **Given** tasks with different due dates  
   **When** the user sorts by due date  
   **Then** the tasks are listed in due-date order.

5. **10 tasks per page**

   **Given** a user with 11 matching tasks  
   **When** the user views the first page, or calls `GET /api/tasks?page=<first page>`  
   **Then** exactly 10 tasks are returned  
   **And** the next page returns the remaining 1 task.

6. **Exactly one full page**

   **Given** a user with exactly 10 matching tasks  
   **When** the user views the task list  
   **Then** all 10 tasks are shown on one page.

7. **Results respect role**

   **Given** a `user` and tasks owned by other users that match the search or filter  
   **When** the user searches or filters  
   **Then** only the user's own tasks are returned (US-03).

## Validation rules

- Text search applies to the task title.
- Filters: status (To Do, In Progress, Done) and priority (Low, Medium, High).
- Sorting: by due date.
- Page size: 10 tasks per page.
- API: `GET /api/tasks?q=&status=&priority=&page=`.

## Out of scope

- Creating, editing and deleting tasks (US-05, US-07).
- Dashboard (US-04).
- Visual design of the list and controls.

## Open questions

- Is the search case-sensitive? Partial or whole-word match?
- Is the description excluded from search, or also searched?
- When status, priority and search are combined, are they applied together (AND)?
- Is sorting ascending, descending, or user-selectable? Is sort exposed in the API (not listed in the query parameters)?
- Where do tasks without a due date appear in the sort order (if due date is optional)?
- How are tasks with the same due date ordered?
- What are the exact API values for `status` and `priority` (for example `To Do`, `todo`, `TODO`)?
- Is the first page number 0 or 1?
- With exactly 10 matching tasks, what does the next page return, and are next-page controls shown?
- What is returned for a page beyond the last page, or an invalid `page`, `status` or `priority` value?
- What is shown when no tasks match?
- Does the API response include the total count or number of pages?
