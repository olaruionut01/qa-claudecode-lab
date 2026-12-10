# US-02: Login and logout

## User story

As a registered user, I want to log in and log out securely, so that I can access my account and end my session when I am finished.

## Acceptance criteria

1. **Successful login**

   **Given** a registered, active user with a valid email address and password  
   **When** the user submits the correct credentials  
   **Then** the user is authenticated and receives a session cookie.

2. **Invalid credentials**

   **Given** a registered user  
   **When** the user submits an incorrect email address or password  
   **Then** the login fails  
   **And** the same generic error is returned whether the email address or the password was incorrect, so the response does not reveal which credential was wrong.

3. **Account lockout**

   **Given** a user has made 4 failed login attempts  
   **When** the user submits incorrect credentials for the fifth time  
   **Then** the account is locked for 5 minutes.

4. **Login during lockout**

   **Given** the account is locked  
   **When** the user submits the correct credentials before the 5-minute lockout expires  
   **Then** login is denied.

5. **Login after lockout**

   **Given** the 5-minute lockout period has expired  
   **When** the user submits the correct credentials  
   **Then** login succeeds and the user receives a session cookie.

6. **Successful logout**

   **Given** the user is authenticated  
   **When** the user logs out  
   **Then** the session ends and the session cookie is cleared or invalidated.

7. **Access after logout**

   **Given** the user has logged out  
   **When** the user tries to access an authenticated page or API endpoint using the ended session  
   **Then** access is denied.

## Validation rules

- A user must provide an email address and password to log in.
- Invalid email or password must produce the same generic login error.
- Five failed login attempts lock the account for 5 minutes.
- A locked account cannot log in until the 5-minute lockout period expires.
- Successful login creates a session cookie.
- Logout ends the session and clears or invalidates its cookie.

## Out of scope

- User registration and password creation.
- Password reset or password changes.
- Multi-factor authentication.
- Account deactivation and role management.
- The exact login error message text and visual design.

## Open questions

- Must the five failed attempts be consecutive, or do they count within some time window?
- Does a successful login reset the failed-attempt counter?
- Do failed attempts with an email address that is not registered count toward any lockout?
- Is a login at exactly 5:00 after the lockout started allowed? Can the lockout duration be controlled in the test environment?
- Are failed attempts counted per account, per IP address, or both?
- Does the account lockout apply to admin accounts?
- What are the session cookie’s name, lifetime, and security attributes?
- Should a locked account receive the same generic error as other failed logins?
- What should happen if the user logs out after the session has already expired?
- What does a request with an ended session receive in the UI and in the API (status code, redirect)?
- What does a failed login return in the API (status code, body)?