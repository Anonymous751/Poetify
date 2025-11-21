List all profiles
GET /profiles/


Token required? ❌ No

Body: None

Headers: None required (optional: Authorization if logged-in)

Returns JSON list of all profiles.

2️⃣ Create a profile
POST /profiles/


Token required? ✅ Yes (Authorization: Bearer <access_token>)

Body (JSON):

{
  "bio": "I am a poet",
  "avatar": null,
  "location": "Delhi, India",
  "website": "https://example.com",
  "is_verified_poet": false
}


⚠ The user field is automatically set from the JWT token, no need to include it.

3️⃣ Retrieve a single profile
GET /profiles/<id>/


Token required? ❌ No

Body: None

Headers: Optional Authorization

Returns JSON of that profile.

4️⃣ Update a profile
PUT /profiles/<id>/   OR   PATCH /profiles/<id>/


Token required? ✅ Yes (Authorization: Bearer <access_token>)

Body (JSON): Only include the fields you want to update, e.g.:

{
  "bio": "Updated bio",
  "location": "Mumbai, India"
}


PUT replaces all fields; PATCH updates only what you send.

5️⃣ Delete a profile
DELETE /profiles/<id>/


Token required? ✅ Yes (Authorization: Bearer <access_token>)

Body: None