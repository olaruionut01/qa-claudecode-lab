# US-04: Dashboard

## User story

As a logged-in user, I want a dashboard summarizing my tasks, so that I can see my workload and anything overdue at a glance.

## Acceptance criteria

1. **Counts per status (regular user)**

   **Given** a `user` with a known number of tasks in To Do, In Progress and Done, and other users with their own tasks  
   **When** the user opens the dashboard  
   **Then** each status shows a count equal to the number of that user's own tasks in that status.

2. **Counts per status (admin)**

   **Given** an `admin` and tasks owned by several users  
   **When** the admin opens the dashboard  
   **Then** each status shows a count equal to the number of all users' tasks in that status.

3. **Counts update after a change**

   **Given** the dashboard shows counts per status  
   **When** one of the covered tasks changes status and the dashboard is reloaded  
   **Then** the counts reflect the new status.

4. **Five most recent tasks**

   **Given** a user with more than 5 tasks, created one after another through the API  
   **When** the user opens the dashboard  
   **Then** exactly 5 tasks are listed: the 5 most recently created, newest first.

5. **Fewer than five tasks**

   **Given** a user with fewer than 5 tasks (for example 3, or none)  
   **When** the user opens the dashboard  
   **Then** all of the user's tasks are listed, newest first (none when the user has no tasks).

6. **Overdue badge shown**

   **Given** a task in To Do or In Progress whose due date is before today (set up by creating the task through the API and then editing its due date to yesterday)  
   **When** the user opens the dashboard  
   **Then** an overdue badge is shown.

7. **Done tasks are not overdue**

   **Given** the user's only task with a due date before today has status Done  
   **When** the user opens the dashboard  
   **Then** no overdue badge is shown.

8. **Task due today is not overdue**

   **Given** the user's only task in To Do or In Progress has a due date of today  
   **When** the user opens the dashboard  
   **Then** no overdue badge is shown.

9. **No overdue badge for future due dates**

   **Given** the user's only tasks have due dates in the future  
   **When** the user opens the dashboard  
   **Then** no overdue badge is shown.

10. **Dashboard matches task data**

    **Given** the tasks returned by `GET /api/tasks` for the same user (a `user`'s own tasks, or all tasks for an `admin`)  
    **When** the user opens the dashboard  
    **Then** each status count equals the number of tasks with that status returned by `GET /api/tasks` (across all pages)  
    **And** every task listed as recent is one of the tasks returned by `GET /api/tasks`.

## Validation rules

- The dashboard shows a count per status (To Do, In Progress, Done).
- A regular `user`'s dashboard covers their own tasks; an `admin`'s dashboard covers all tasks.
- "Most recent" tasks are ordered by creation time, newest first; up to five are shown, or all available tasks when there are fewer than five.
- A task is overdue when its due date is before today and its status is not Done.
- The dashboard shows an overdue badge.
- Tests create task data through the API; `/api/test/reset` seeds users but no tasks.

## Out of scope

- Creating, editing and deleting tasks (US-05, US-07).
- Search, filter and pagination (US-08).
- A separate dashboard API endpoint (deferred; not required).
- Visual design of the dashboard and badge (deferred).

## Open questions

- Which timezone defines "today" for the overdue check?
- Is the overdue badge shown per task, as a total count, or both?
