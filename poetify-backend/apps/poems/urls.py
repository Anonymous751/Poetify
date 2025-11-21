from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PoemViewSet, TagViewSet, CategoryViewSet,
    LikeViewSet, CommentViewSet, CollectionViewSet, CollectionItemViewSet,
    PoemListCreateView, PoemDetailView
)

# -------------------- DRF ROUTER --------------------
router = DefaultRouter()  # Create a default DRF router to automatically generate CRUD URLs

# -------------------- Poem endpoints --------------------
router.register(
    r'poems',        # URL prefix: /poems/
    PoemViewSet,     # ViewSet handling poems
    basename='poem'  # Base name for reverse URL lookups
)
# Generated endpoints for PoemViewSet:
# GET    /poems/           → list all poems
# POST   /poems/           → create a new poem
# GET    /poems/{id}/      → retrieve a single poem
# PUT    /poems/{id}/      → update a poem
# PATCH  /poems/{id}/      → partial update
# DELETE /poems/{id}/      → delete a poem
# POST   /poems/{id}/like/ → custom action to like/unlike a poem

# -------------------- Tag endpoints --------------------
router.register(
    r'tags',
    TagViewSet,
    basename='tag'
)
# CRUD for tags:
# GET    /tags/       → list all tags
# POST   /tags/       → create a tag
# GET    /tags/{id}/  → retrieve a single tag
# PUT    /tags/{id}/  → update a tag
# PATCH  /tags/{id}/  → partial update
# DELETE /tags/{id}/  → delete a tag

# -------------------- Category endpoints --------------------
router.register(
    r'categories',
    CategoryViewSet,
    basename='category'
)
# CRUD for categories:
# GET    /categories/
# POST   /categories/
# GET    /categories/{id}/
# PUT    /categories/{id}/
# PATCH  /categories/{id}/
# DELETE /categories/{id}/

# -------------------- Like endpoints --------------------
router.register(
    r'likes',
    LikeViewSet,
    basename='like'
)
# CRUD for likes:
# GET    /likes/           → list all likes
# POST   /likes/           → create a like (user automatically set)
# GET    /likes/{id}/      → retrieve a like
# PUT    /likes/{id}/      → update a like
# PATCH  /likes/{id}/      → partial update
# DELETE /likes/{id}/      → delete a like

# -------------------- Comment endpoints --------------------
router.register(
    r'comments',
    CommentViewSet,
    basename='comment'
)
# CRUD for comments:
# GET    /comments/       → list all comments
# POST   /comments/       → create a comment (user automatically set)
# GET    /comments/{id}/  → retrieve a comment
# PUT    /comments/{id}/  → update a comment
# PATCH  /comments/{id}/  → partial update
# DELETE /comments/{id}/  → delete a comment

# -------------------- Collection endpoints --------------------
router.register(
    r'collections',
    CollectionViewSet,
    basename='collection'
)
# CRUD for collections:
# GET    /collections/
# POST   /collections/       → create a collection (user automatically set)
# GET    /collections/{id}/
# PUT    /collections/{id}/
# PATCH  /collections/{id}/
# DELETE /collections/{id}/

# -------------------- CollectionItem endpoints --------------------
router.register(
    r'collection-items',
    CollectionItemViewSet,
    basename='collectionitem'
)
# CRUD for collection items:
# GET    /collection-items/
# POST   /collection-items/  → create a collection item
# GET    /collection-items/{id}/
# PUT    /collection-items/{id}/
# PATCH  /collection-items/{id}/
# DELETE /collection-items/{id}/


urlpatterns = [
    # DRF router views
    path('', include(router.urls)),
]
