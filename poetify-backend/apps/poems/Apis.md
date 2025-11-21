🎭 1. List All Poems
GET /api/poems/poems/

🔓 Public — No token needed

Response:

[
  {
    "id": 1,
    "author": {
      "id": 5,
      "username": "lexi",
      "email": "lexi@example.com"
    },
    "title": "Ishq",
    "content": "Main tenu pyaar karda...",
    "language": "PN",
    "tags": [1, 2],
    "category": 1,
    "is_published": true,
    "is_featured": false,
    "likes_count": 4,
    "views_count": 21,
    "created_at": "2025-01-20T10:21:30Z"
  }
]

✍️ 2. Create Poem
POST /api/poems/poems/

🔒 Token required

Headers:

Authorization: Bearer <token>
Content-Type: application/json

Body (Example):
{
  "title": "Tu Mera Chand",
  "content": "Tu mere dil da sukoon...",
  "language": "PN",
  "tags": ["romantic", "sad"],
  "category": "love",
  "is_published": true,
  "is_featured": false
}


If tag "romantic" or "sad" does not exist → auto create.

Response:
{
  "id": 12,
  "author": {
    "id": 3,
    "username": "poet"
  },
  "title": "Tu Mera Chand",
  "content": "Tu mere dil da sukoon...",
  "language": "PN",
  "tags": ["romantic", "sad"],
  "category": "love",
  "is_published": true,
  "is_featured": false,
  "likes_count": 0,
  "views_count": 0,
  "created_at": "2025-11-21T14:10:12Z"
}

🔍 3. Get Poem by ID
GET /api/poems/poems/<id>/

🔓 Public

Response:

{
  "id": 12,
  "author": { "id": 3, "username": "poet" },
  "title": "Tu Mera Chand",
  "content": "...",
  "tags": ["romantic", "sad"],
  "category": "love"
}

✏️ 4. Update Poem
PUT /api/poems/poems/<id>/

🔒 Token required + must be the author

Body:

{
  "title": "Tu Mera Chand — Updated",
  "content": "Updated content...",
  "tags": ["romantic"],
  "language": "Pn" # any language you want 
}

❌ 5. Delete Poem
DELETE /api/poems/poems/<id>/

🔒 Token required + must be author

Response:

204 No Content

❤️ 6. Like / Unlike Poem
POST /api/poems/poems/<id>/like/

🔒 Token required

Response (if liked):

{ "message": "Poem liked." }


Response (if unliked):

{ "message": "Poem unliked." }

👤 7. Get Logged-in User's Poems
GET /api/poems/poems/me/

🔒 Token required

Response:

[
  {
    "id": 7,
    "title": "Main Tera",
    "language": "EN",
    "is_published": true
  }
]

🏷 TAG APIs
1. List Tags

GET /api/poems/tags/
Public

Response:

["romantic", "sad", "motivation"]

2. Create Tag

POST /api/tags/
🔒 Token required

Body:

{"name": "heartbreak"}

🗂 CATEGORY APIs
Create Category

POST /api/categories/
Body:

{"name": "love"}

💬 COMMENT APIs
Create Comment

POST /api/poems/comments/
🔒 Token required

Body:

{
  "content": "Beautiful poetry ❤️"
}
