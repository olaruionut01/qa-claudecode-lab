# US-02: Login and logout

## User story

As a registered user, I want to log in and log out securely, so that I can access my account and end my session when I am finished.

## Acceptance criteria

1. **Successful login**

   **Given** a registered, active user with a valid email address and password  
   **When** the user submits the correct credentials through the login form or `POST /api/auth/login`  
   **Then** the response sets a session cookie named `taskflow_session` with the `HttpOnly` and `SameSite=Lax` attributes (and `Secure` in production)  
   **And** a following `GET /api/tasks` with that cookie does not return 401.

2. **Invalid credentials**

   **Given** a registered user  
   **When** the user submits a wrong password for their email address, or an email address that is not registered  
   **Then** `POST /api/auth/login` returns 401 with the same generic error in both cases, without revealing which credential was wrong  
   **And** in the UI, the user stays on `/login`, the generic error is displayed, and the email field keeps the entered value  
   **And** no session is established: a following `GET /api/tasks` returns 401.

3. **Missing required fields**

   **Given** the login form or `POST /api/auth/login`  
   **When** the email address or the password is missing or empty  
   **Then** `POST /api/auth/login` returns 422  
   **And** no session is established through either the UI or the API: a following `GET /api/tasks` returns 401.

4. **Correct login after four failed attempts**

   **Given** a user has made 4 consecutive failed login attempts  
   **When** the user submits the correct credentials  
   **Then** login succeeds and the user receives a `taskflow_session` cookie.

5. **Lockout after the fifth consecutive failure**

   **Given** a user has made 4 consecutive failed login attempts  
   **When** the user submits incorrect credentials for the fifth time, starting the lockout  
   **And** then submits the correct credentials before `LOCKOUT_SECONDS` have passed  
   **Then** `POST /api/auth/login` returns 401 with the same generic error used for bad credentials  
   **And** in the UI, the user stays on `/login`, the generic error is displayed, and the email field keeps the entered value  
   **And** no session is established: a following `GET /api/tasks` returns 401.

6. **Failed attempts during lockout do not extend it**

   **Given** the account was locked by a fifth consecutive failed attempt (tests may set `LOCKOUT_SECONDS` to 2)  
   **When** further failed attempts are made during the lockout, and the user submits the correct credentials once `LOCKOUT_SECONDS` have passed since the lockout started  
   **Then** login succeeds and the user receives a `taskflow_session` cookie.

7. **Login at lockout expiry**

   **Given** the account was locked (tests may set `LOCKOUT_SECONDS` to 2)  
   **When** exactly `LOCKOUT_SECONDS` have passed and the user submits the correct credentials  
   **Then** login succeeds and the user receives a `taskflow_session` cookie.

8. **Successful login resets the counter**

   **Given** a user has made 4 failed attempts, then logged in successfully, then made 4 more failed attempts  
   **When** the user submits the correct credentials  
   **Then** login succeeds.

9. **Attempts are counted per account**

   **Given** account A has been locked by 5 consecutive failed attempts  
   **When** the user of account B, with no failed attempts, submits correct credentials  
   **Then** login to account B succeeds.

10. **Lockout applies to admins**

    **Given** an `admin` account  
    **When** 5 consecutive failed login attempts are made for it  
    **Then** the admin account is locked in the same way as a `user` account (criteria 5 to 7).

11. **Successful logout**

    **Given** the user is authenticated  
    **When** the user logs out through the UI or `POST /api/auth/logout`  
    **Then** the session ends and the `taskflow_session` cookie is cleared or invalidated.

12. **Access after logout**

    **Given** the user has logged out  
    **When** a request is sent to an authenticated API endpoint with the ended session's cookie  
    **Then** the API returns 401.

13. **Session expires after inactivity**

    **Given** an authenticated session with no requests for `SESSION_IDLE_SECONDS` (default 1800 seconds; tests may set it to 2)  
    **When** a request is sent to an authenticated API endpoint with that session's cookie  
    **Then** the API returns 401.

14. **Deactivated user cannot log in**

    **Given** a user account deactivated by an admin (US-03)  
    **When** the user submits the correct credentials  
    **Then** login is denied and no session is established: a following `GET /api/tasks` returns 401  
    **And** any session the user had before deactivation also receives 401.

## Validation rules

- Email address and password are required to log in; a missing value is a validation error (API 422).
- A wrong password, an unregistered email and a login during lockout all return API 401 with the same generic login error.
- After a failed login, the UI stays on `/login`, displays the generic error, and keeps the email field filled.
- Failed attempts are counted per account. Attempts for unregistered emails do not lock any account.
- Five consecutive failed attempts lock the account for `LOCKOUT_SECONDS` (default 300 seconds; tests may set it to 2).
- Failed attempts made during an active lockout do not extend it.
- A successful login resets the failed-attempt counter.
- Lockout applies to admin and regular user accounts.
- During lockout, even the correct password is denied. Login succeeds at the exact lockout expiry.
- Successful login sets the `taskflow_session` cookie: `HttpOnly`, `SameSite=Lax`, `Secure` in production.
- The session expires after `SESSION_IDLE_SECONDS` of inactivity (default 1800 seconds, that is 30 minutes; tests may set it to 2).
- Logout ends the session and clears or invalidates its cookie.
- Unauthenticated or expired-session API requests return 401.
- A deactivated user cannot log in, and their existing sessions are invalidated immediately.

## Out of scope

- User registration and password creation.
- Password reset or password changes.
- Multi-factor authentication.
- Role management and how deactivation is triggered (US-03).
- The exact login error message text and visual design (deferred).
- Detailed JSON success-response schemas (deferred to the OpenAPI contract).
- Logging out after the session has already expired (deferred).

## Open questions

- What visible result does the UI show when the email address or password is missing?
- What does the UI do when a session has ended or expired (for example, redirect or message)?
- What response does a deactivated user get when logging in: the same 401 and generic error, or a different one?
- After a lockout expires, does the failed-attempt counter start again from zero?
