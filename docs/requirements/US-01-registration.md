# US-01: Registration

## User story

As a new visitor, I want to register with my email address, display name and password, so that I can have my own TaskFlow account.

## Acceptance criteria

1. **Successful registration**

   **Given** an email address that is valid, at most 254 characters and not yet registered, a display name of 2 to 50 characters, and a password of 8 to 64 characters containing at least one letter and one digit (and, in the UI, a matching password confirmation)  
   **When** the visitor submits the registration form or `POST /api/auth/register`  
   **Then** an account with the `user` role is created and the visitor can log in with that email and password (US-02)  
   **And** the visitor is not logged in automatically: a following `GET /api/tasks` without logging in returns 401.

2. **Duplicate email (case-insensitive)**

   **Given** an account already exists for `user@example.com`  
   **When** a visitor registers with `user@example.com`, `USER@Example.com` or ` user@example.com ` (surrounding spaces)  
   **Then** `POST /api/auth/register` returns 409 and no second account is created.

3. **Invalid email format**

   **Given** otherwise valid registration data and an email address that fails standard email format validation (for example, a value with no `@`)  
   **When** the visitor submits the registration  
   **Then** `POST /api/auth/register` returns 422 and no account is created.

4. **Email length boundary**

   **Given** otherwise valid registration data  
   **When** the email address is 255 characters long  
   **Then** `POST /api/auth/register` returns 422 and no account is created  
   **And** a valid email address of exactly 254 characters is accepted.

5. **Password length boundaries**

   **Given** otherwise valid registration data  
   **When** the password is 7 or 65 characters long  
   **Then** `POST /api/auth/register` returns 422 and no account is created  
   **And** passwords of exactly 8 and exactly 64 characters are accepted  
   **And** leading and trailing spaces in a password are kept as entered and count toward its length.

6. **Password composition**

   **Given** otherwise valid registration data  
   **When** the password contains only letters, only digits, or neither a letter nor a digit  
   **Then** `POST /api/auth/register` returns 422 and no account is created.

7. **Display name length boundaries**

   **Given** otherwise valid registration data  
   **When** the display name is 1 or 51 characters long after surrounding spaces are trimmed, or contains only spaces  
   **Then** `POST /api/auth/register` returns 422 and no account is created  
   **And** display names of exactly 2 and exactly 50 characters (after trimming) are accepted.

8. **Password confirmation (UI only)**

   **Given** otherwise valid registration data in the registration form  
   **When** the password confirmation does not match the password  
   **Then** no account is created  
   **And** `POST /api/auth/register` has no confirmation field: the API accepts the password once.

9. **Same rules in UI and API**

   **Given** the same invalid registration data (other than the UI-only confirmation)  
   **When** it is submitted through the HTML form and through `POST /api/auth/register`  
   **Then** no account is created by either, and the API returns 422 (or 409 for a duplicate email).

## Validation rules

- Email is required, must pass standard email format validation, is at most 254 characters, and must be unique (case-insensitive).
- Surrounding spaces are trimmed from the email and display name before validation; whitespace-only required values are invalid.
- Display name is required, 2 to 50 characters after trimming.
- Password is required, 8 to 64 characters, with at least one letter and at least one digit. Passwords are kept exactly as entered (not trimmed).
- The form collects a password and a matching password confirmation. The confirmation is UI-only; the API accepts the password once.
- A new account always has the `user` role and is not logged in automatically.
- API errors: validation errors return 422; a duplicate email returns 409 (this reveals that the email is registered, an accepted tradeoff).
- The UI and the API apply the same rules (shared service layer), except the UI-only password confirmation.

## Out of scope

- Login, logout and account lockout (US-02).
- Roles and account deactivation (US-03).
- Password reset or change.
- Email verification.
- Exact error message text and visual design (deferred).
- Detailed JSON success-response schemas (deferred to the OpenAPI contract).
- Unicode and emoji length edge cases (deferred).

## Open questions

- What visible result does the registration form show on a validation failure, a duplicate email, or a confirmation mismatch?
- If a registration request includes a role field, is the field ignored or rejected with 422?
- Which validator defines "standard email format", and how are borderline addresses treated?
- How can a test confirm that no account was created (for example, admin `GET /api/users` once its response schema is defined)?

**Deferred (see decisions.md):**

- Do non-ASCII letters (for example `é`) count as letters in a password, and how are Unicode and emoji characters counted in lengths?
