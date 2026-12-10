# US-01: Registration

## User story

As a new visitor, I want to register with my email address, display name and password, so that I can have my own TaskFlow account.

## Acceptance criteria

1. **Successful registration**

   **Given** an email address that is valid and not yet registered, a display name of 2 to 50 characters, and a password of 8 to 64 characters containing at least one letter and one digit  
   **When** the visitor submits the registration form or `POST /api/auth/register`  
   **Then** the account is created.

2. **Duplicate email**

   **Given** an account already exists for an email address  
   **When** a visitor registers with the same email address  
   **Then** registration is rejected and no second account is created.

3. **Invalid email format**

   **Given** an email address that is not a valid email format  
   **When** the visitor submits the registration  
   **Then** registration is rejected and no account is created.

4. **Password length boundaries**

   **Given** otherwise valid registration data  
   **When** the password is 7 or 65 characters long  
   **Then** registration is rejected and no account is created  
   **And** passwords of exactly 8 and exactly 64 characters are accepted.

5. **Password composition**

   **Given** otherwise valid registration data  
   **When** the password contains only letters, or only digits  
   **Then** registration is rejected and no account is created.

6. **Display name length boundaries**

   **Given** otherwise valid registration data  
   **When** the display name is 1 or 51 characters long  
   **Then** registration is rejected and no account is created  
   **And** display names of exactly 2 and exactly 50 characters are accepted.

7. **Same rules in UI and API**

   **Given** the same invalid registration data  
   **When** it is submitted through the HTML form and through `POST /api/auth/register`  
   **Then** both reject it and no account is created.

## Validation rules

- Email is required, must be a valid format and must be unique.
- Display name is required, 2 to 50 characters.
- Password is required, 8 to 64 characters, with at least one letter and at least one digit.
- The form collects a password and a password confirmation.
- The UI and the API apply the same rules (shared service layer).

## Out of scope

- Login, logout and account lockout (US-02).
- Roles and account deactivation (US-03).
- Password reset or change.
- Email verification.
- Exact error message text and visual design.

## Open questions

- Must the confirmation match the password, and what happens if it does not? (The overview lists the field but not the rule.)
- Which email formats are valid and invalid (examples)? Is there a maximum email length?
- Is the email uniqueness check case-insensitive? Is surrounding whitespace trimmed?
- What counts as a "letter" and a "digit" in a password (ASCII only, or any Unicode letter)? Is a symbols-only password rejected?
- How can a test confirm that no account was created (for example via admin `GET /api/users`)?
- Are leading/trailing spaces counted in display name and password length?
- What role does a newly registered user get? Can an admin be created through registration?
- Is the user logged in automatically after registering?
- What does the API return on success and on each validation failure (status codes, body)?
- Does a duplicate-email error reveal that the email is already registered?
