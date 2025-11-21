# -------------------- IMPORTS --------------------
# Step 1: Import DRF classes for building API views and permissions
from rest_framework import generics, viewsets, permissions
from rest_framework.permissions import AllowAny
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.request import Request

from rest_framework.permissions import IsAuthenticated

# Step 2: Import models (database tables) and serializers (convert models to JSON)
from .models import Poem, Tag, Category, Like, Comment, Collection, CollectionItem
from .serializers import (
    PoemSerializer, TagSerializer, CategorySerializer,
    LikeSerializer, CommentSerializer,
    CollectionSerializer, CollectionItemSerializer
)


# -------------------- GENERIC VIEWS --------------------
# Step 3: Use generic views for simple list/create and detail operations

class PoemListCreateView(generics.ListCreateAPIView):
    """
    Step 3a: List all poems or create a new poem
    - GET  → list all poems
    - POST → create a new poem
    """
    queryset = Poem.objects.all().order_by('-id')  # Fetch all poems, newest first
    serializer_class = PoemSerializer  # Convert Poem objects <-> JSON
    permission_classes = [AllowAny]  # Anyone (logged-in or not) can view or create

    # Optional: Filter poems by category
    # def get_queryset(self):
    #     queryset = Poem.objects.all().order_by('-id')
    #     category = self.request.query_params.get("category")
    #     if category:
    #         queryset = queryset.filter(category__slug__iexact=category)
    #     return queryset


class PoemDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Step 3b: Retrieve, update, or delete a single poem
    - GET    → retrieve a poem
    - PUT    → update the entire poem
    - PATCH  → update part of the poem
    - DELETE → delete a poem
    """
    queryset = Poem.objects.all()  # Works with all poems
    serializer_class = PoemSerializer
    permission_classes = [AllowAny]  # Anyone can view, adjust if needed


# -------------------- VIEWSETS --------------------
# Step 4: Use ViewSets for more complex operations and CRUD endpoints

from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Poem, Like
from .serializers import PoemSerializer

class PoemViewSet(viewsets.ModelViewSet):
    queryset = Poem.objects.all()
    serializer_class = PoemSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    @action(detail=True, methods=['POST'])
    def like(self, request, pk=None):
        poem = self.get_object()
        poem.likes_count += 1
        poem.save()
        return Response({"message": "Liked"})
    
     # -------------------- /poems/me/ --------------------

    @action(detail=False, methods=['GET'], permission_classes=[IsAuthenticated])
    def me(self, request):
        """Return poems created by the logged-in user."""
        poems = Poem.objects.filter(author=request.user)
        serializer = self.get_serializer(poems, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['POST'], permission_classes=[IsAuthenticated])
    def comments(self, request, pk=None):
        poem = self.get_object()
        content = request.data.get("content")  # NOT text

        if not content:
            return Response({"error": "Comment content required"}, status=400)

        Comment.objects.create(poem=poem, user=request.user, content=content)

        return Response({"message": "Comment added"})

        
# Step 5: Tag, Category, Like, Comment, Collection, and CollectionItem ViewSets

class TagViewSet(viewsets.ModelViewSet):
    """
    CRUD operations for Tags
    - Anyone can read, only logged-in can modify
    """
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class CategoryViewSet(viewsets.ModelViewSet):
    """
    CRUD operations for Categories
    - Anyone can read, only logged-in can modify
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class LikeViewSet(viewsets.ModelViewSet):
    """
    CRUD operations for Likes
    - Only logged-in users can access
    """
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Automatically link like to logged-in user
        serializer.save(user=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    """
    CRUD operations for Comments
    - Anyone can read, logged-in users can write
    """
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # Link comment to logged-in user
        serializer.save(user=self.request.user)


class CollectionViewSet(viewsets.ModelViewSet):
    """
    CRUD operations for Collections
    - Only logged-in users can access
    """
    queryset = Collection.objects.all()
    serializer_class = CollectionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Set owner of collection to logged-in user
        serializer.save(user=self.request.user)


class CollectionItemViewSet(viewsets.ModelViewSet):
    """
    CRUD operations for Collection Items
    - Only logged-in users can access
    """
    queryset = CollectionItem.objects.all()
    serializer_class = CollectionItemSerializer
    permission_classes = [permissions.IsAuthenticated]
