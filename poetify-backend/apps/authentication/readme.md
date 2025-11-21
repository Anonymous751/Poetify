🚀 1. User Registration & Management (djoser.urls)
Register a new user

POST /auth/users/

List all users (if enabled)

GET /auth/users/

Get a single user

GET /auth/users/{id}/

Update user (PUT)

PUT /auth/users/{id}/

Partial update user (PATCH)

PATCH /auth/users/{id}/

Delete user

DELETE /auth/users/{id}/

Get current logged-in user

GET /auth/users/me/

Update current logged-in user

PATCH /auth/users/me/



🗝️ 2. Password Endpoints
Change password (logged in)

POST /auth/users/set_password/

Reset password (send email with reset link)

POST /auth/users/reset_password/

Confirm password reset

POST /auth/users/reset_password_confirm/
-----------------------------------------------------------

📧 3. Email Endpoints (Optional)

(Used only if you enable activation or email confirmation)

Send activation email

POST /auth/users/resend_activation/

Activate account

POST /auth/users/activation/

Send email confirmation

POST /auth/users/set_email/

Confirm new email

POST /auth/users/set_email_confirm/
-------------------------------------------------------------

🔐 4. JWT Endpoints (djoser.urls.jwt)
Login → get access & refresh token

POST /auth/jwt/create/

Request:
{
  "email": "user@example.com",
  "password": "password123"
}


Response:

{
  "refresh": "xxxx",
  "access": "xxxx"
}

Refresh access token

POST /auth/jwt/refresh/

Verify a token

POST /auth/jwt/verify/






------------------------------------------------------------------
Djoser + JWT Full CheetSheet
------------------------------------------------------------------

🔥 DJOSER + JWT Full API Cheat Sheet
📌 1. Register New User
POST /auth/users/

🔐 Token NOT required

BODY:
{
  "username": "lexi_user",
  "email": "user@example.com",
  "password": "12345678",
  "re_password": "12345678"
}

RESPONSE:
{
  "id": 1,
  "username": "lexi_user",
  "email": "user@example.com"
}

📌 2. Login (JWT Token Obtain)
POST /auth/jwt/create/

🔐 Token NOT required

BODY:
{
  "username": "lexi_user",
  "password": "12345678"
}

RESPONSE:
{
  "refresh": "xxxxx",
  "access": "yyyyy"
}

📌 3. Get Logged In User (ME endpoint)
GET /auth/users/me/

🔐 Token REQUIRED → include in headers:

Authorization: Bearer <access_token>

RESPONSE:
{
  "id": 1,
  "username": "lexi_user",
  "email": "user@example.com"
}

📌 4. List All Users
GET /auth/users/

🔐 Token optional (depending on HIDE_USERS)

➡️ Must set in settings:

"HIDE_USERS": False

📌 5. User Detail
GET /auth/users/{id}/

🔐 Token optional

📌 6. Refresh JWT Token
POST /auth/jwt/refresh/

🔐 Token NOT required

BODY:
{
  "refresh": "your_refresh_token"
}

RESPONSE:
{
  "access": "new_access_token"
}

📌 7. Verify JWT Token
POST /auth/jwt/verify/

🔐 No token required

BODY:
{
  "token": "access_or_refresh"
}

📌 8. Activate Account (If activation enabled)
POST /auth/users/activation/
BODY:
{
  "uid": "ABC123",
  "token": "XYZ"
}

📌 9. Send Reset Password Email
POST /auth/users/reset_password/
{
  "email": "user@example.com"
}

📌 10. Confirm Reset Password
POST /auth/users/reset_password_confirm/
BODY:
{
  "uid": "X",
  "token": "Y",
  "new_password": "12345678",
  "re_new_password": "12345678"
}

📌 11. Change Password (Logged In User)
POST /auth/users/set_password/

🔐 Token REQUIRED

BODY:
{
  "current_password": "oldpass",
  "new_password": "newpass123",
  "re_new_password": "newpass123"
}

📌 12. Set / Change Email
POST /auth/users/set_email/

🔐 Token REQUIRED

BODY:
{
  "email": "new@example.com"
}

📌 13. Re-send Activation Email
POST /auth/users/resend_activation/
{
  "email": "user@example.com"
}

📌 14. Delete User Account
DELETE /auth/users/me/

🔐 Token REQUIRED