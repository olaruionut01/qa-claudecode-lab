# US-04: Dashboard

## User story

As a logged-in user, I want a dashboard summarizing my tasks, so that I can see my workload and anything overdue at a glance.

## Acceptance criteria

1. **Counts per status**

   **Given** a user with a known number of tasks in To Do, In Progress and Done  
   **When** the user opens the dashboard  
   **Then** each status shows a count equal to the number of that user's tasks in that status.

2. **Counts update after a change**

   **Given** the dashboard shows counts per status  
   **When** one of the user's tasks changes status and the dashboard is reloaded  
   **Then** the counts reflect the new status.

3. **Five most recent tasks**

   **Given** a user with more than 5 tasks  
   **When** the user opens the dashboard  
   **Then** exactly 5 tasks are listed, and they are the 5 most recent.

4. **Overdue badge shown**

   **Given** a task whose due date has passed  
   **When** the user opens the dashboard  
   **Then** an overdue badge is shown.

5. **No overdue badge for future due dates**

   **Given** the user's only tasks have due dates in the future  
   **When** the user opens the dashboard  
   **Then** no overdue badge is shown.

6. **Dashboard matches task data**

   **Given** a user's tasks as returned by `GET /api/tasks`  
   **When** the user opens the dashboard  
   **Then** each status count equals the number of that user's tasks with that status returned by `GET /api/tasks` (across all pages)  
   **And** every task listed as recent is one of the tasks returned by `GET /api/tasks`.

## Validation rules

- The dashboard shows a count per status (To Do, In Progress, Done).
- The dashboard lists the 5 most recent tasks.
- The dashboard shows an overdue badge.
- A `user` sees data only for their own tasks (US-03).

## Out of scope

- Creating, editing and deleting tasks (US-05, US-07).
- Search, filter and pagination (US-08).
- Visual design of the dashboard and badge.

## Open questions

- Is "most recent" based on creation date, last update, or due date?
- What is listed when the user has fewer than 5 tasks, or none?
- Exact overdue definition: are Done tasks excluded? Is a task due today overdue? Which timezone?
- Is the overdue badge shown per task, as a total count, or both?
- Does an admin's dashboard cover their own tasks or all users' tasks?
- Is there an API endpoint for dashboard data, or is it UI-only?
- How do tests set up an overdue task, given that a due date in the past is rejected on create (US-05)? (Seed data, editing to a past date, or clock control?)
