. Your Final API Route Structure (Recommended)
🔹 AUTHENTICATION (Handled by Djoser)

Base path:

/auth/

Purpose	Method	URL
Register new user	POST	/auth/users/
List all users (optional)	GET	/auth/users/
Retrieve single user	GET	/auth/users/<id>/
Update logged-in user	PATCH	/auth/users/me/
Get logged-in user	GET	/auth/users/me/
Delete logged-in user	DELETE	/auth/users/me/
Login (JWT)	POST	/auth/jwt/create/
Refresh JWT	POST	/auth/jwt/refresh/
Verify JWT	POST	/auth/jwt/verify/
Send reset password email	POST	/auth/users/reset_password/
Confirm reset password	POST	/auth/users/reset_password_confirm/
Change password	POST	/auth/users/set_password/
✅ 2. USER + PROFILE ROUTES (Your Custom App)

Base path:

/api/users/

Purpose	Method	URL
Get any user public profile	GET	/api/users/<username>/
Update user profile (bio, avatar, location)	PATCH	/api/users/<username>/profile/
Get profile	GET	/api/users/<username>/profile/
List all profiles (optional)	GET	/api/users/profiles/

☑ These ensure:

Djoser handles authentication + registration

Your views handle Profile + public user data

✅ 3. POEMS ROUTES

Base path:

/api/poems/

Purpose	Method	URL
List all poems	GET	/api/poems/
Create poem	POST	/api/poems/
Retrieve poem	GET	/api/poems/<id>/
Update poem	PUT/PATCH	/api/poems/<id>/
Delete poem	DELETE	/api/poems/<id>/
Like poem	POST	/api/poems/<id>/like/
Unlike poem	POST	/api/poems/<id>/unlike/
My poems	GET	/api/poems/me/
✅ 4. FOLLOWS SYSTEM ROUTES

Base path:

/api/follows/

Purpose	Method	URL
Follow a user	POST	/api/follows/<username>/follow/
Unfollow user	POST	/api/follows/<username>/unfollow/
List followers	GET	/api/follows/<username>/followers/
List following	GET	/api/follows/<username>/following/