1️⃣ Authentication (Djoser + JWT)
Action	Method & URL	Body	Token Required
Register	POST /auth/users/	{ "username": "lexi", "email": "lexi@example.com", "password": "pass1234" }	❌
Login / Get JWT	POST /auth/jwt/create/	{ "email": "lexi@example.com", "password": "pass1234" }	❌
Refresh JWT	POST /auth/jwt/refresh/	{ "refresh": "<refresh_token>" }	❌
Reset Password	POST /auth/users/reset_password/	{ "email": "lexi@example.com" }	❌
2️⃣ Poems

Base URL: /api/poems/

Action	Method & URL	Body Example	Token Required	Notes
List all poems	GET /api/poems/	❌	❌	Public
Get poem by ID	GET /api/poems/<id>/	❌	❌	Public
Create poem	POST /api/poems/	{ "title": "Tu Mera Chand", "content": "...", "language": "PN", "tags": ["romantic","sad"], "category": "love", "is_published": true, "is_featured": false }	✅	Tags/categories auto-create
Update poem	PUT /api/poems/<id>/	{ "title": "Updated", "content": "...", "tags": ["romantic"], "category": "love" }	✅ + author only	Full update
Delete poem	DELETE /api/poems/<id>/	❌	✅ + author only	204 No Content
Like / Unlike poem	POST /api/poems/<id>/like/	❌	✅	Returns message
My poems	GET /api/poems/me/	❌	✅	Returns logged-in user's poems
Add comment	POST /api/poems/<id>/comments/	{ "text": "Beautiful poetry ❤️" }	✅	Returns message
3️⃣ Tags

Base URL: /api/tags/

Action	Method & URL	Body	Token Required	Notes
List tags	GET /api/tags/	❌	❌	Public
Create tag	POST /api/tags/	{ "name": "heartbreak" }	✅	Returns tag object {id, name, slug}
4️⃣ Categories

Base URL: /api/categories/

Action	Method & URL	Body	Token Required	Notes
Create category	POST /api/categories/	{ "name": "love" }	✅	Returns {id, name, slug}
List categories	GET /api/categories/	❌	❌	Optional if implemented
5️⃣ Comments

Base URL: /api/comments/

Action	Method & URL	Body	Token Required	Notes
Create comment	POST /api/comments/	{ "poem": 12, "content": "Beautiful poetry ❤️" }	✅	Returns comment object
List comments	GET /api/comments/	❌	❌	Optional, can filter by poem
6️⃣ Likes

Base URL: /api/likes/

Action	Method & URL	Body	Token Required	Notes
List likes	GET /api/likes/	❌	✅	Returns all likes of current user
Create like	POST /api/likes/	{ "poem": 12 }	✅	User auto-set
Retrieve / Update / Delete like	GET/PUT/PATCH/DELETE /api/likes/<id>/	❌	✅	Optional
7️⃣ Collections & Collection Items

Base URL: /api/collections/

Action	Method & URL	Body	Token Required	Notes
List collections	GET /api/collections/	❌	✅	Logged-in user's collections
Create collection	POST /api/collections/	{ "title": "My Favs" }	✅	User auto-set
Add item	POST /api/collection-items/	{ "collection": 1, "poem": 12 }	✅	Adds poem to collection
8️⃣ Follow / Followers

Base URL: /api/follows/

Action	Method & URL	Body	Token Required	Notes
Follow / Unfollow user	POST /api/follows/<user_id>/follow/	❌	✅	Toggles follow/unfollow
My followers	GET /api/follows/followers/	❌	✅	Returns list of users following me
My following	GET /api/follows/following/	❌	✅	Returns list of users I follow
Followers/following stats	GET /api/follows/stats/	❌	✅	Returns counts
9️⃣ Users (Optional)

Base URL: /api/users/

Action	Method & URL	Body	Token Required	Notes
Get profile	GET /api/users/<id>/	❌	❌	Returns user info
Update profile	PUT/PATCH /api/users/<id>/	{...}	✅	Only self