# -------------------- FOLLOW VIEWSET --------------------
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import viewsets, permissions
from django.contrib.auth import get_user_model # For getting the user to follow
from .models import Follow
from .serializers import FollowSerializer

User = get_user_model()   # ← IMPORTANT

class FollowViewSet(viewsets.ModelViewSet):
    """
    API endpoints for managing follow relationships.
    - Full CRUD is allowed (list, retrieve, create, update, delete).
    - Users must be logged in to access any endpoint.
    """
    queryset = Follow.objects.all()  # All follow relationships in the database
    serializer_class = FollowSerializer  # Serializer to convert Follow model <-> JSON
    permission_classes = [permissions.IsAuthenticated]  # Only logged-in users can access

    # -------------------- CUSTOM FOLLOW/UNFOLLOW ACTION --------------------
    @action(detail=True, methods=['POST'])
    def follow(self, request, pk=None):
        """
        Custom action to follow or unfollow a user.
        - URL: POST /follows/{id}/follow/
        - 'id' in the URL (pk) is the **user to follow/unfollow**.
        - If the user is already followed → unfollow.
        - If the user is not followed → follow.
        """
        # Step 1: Get the user to follow using the ID from URL
        user_to_follow = User.objects.get(pk=pk)

        # Step 2: Create a Follow object if it doesn't exist
        # 'follower' = current logged-in user
        # 'following' = user_to_follow
        follow, created = Follow.objects.get_or_create(
            follower=request.user,
            following=user_to_follow
        )

        # Step 3: If already followed, delete the follow (unfollow)
        if not created:
            follow.delete()
            return Response({'status': 'unfollowed'})  # Return a JSON response

        # Step 4: If not followed before, return 'followed' status
        return Response({'status': 'followed'})
    
     # -------------------- FOLLOWERS LIST --------------------
    @action(detail=False, methods=['GET'])
    def followers(self, request):
        """
        Return users who follow the logged-in user.
        URL: GET /api/follows/followers/
        """
        user = request.user
        followers = user.followers.all().values(
            "follower__id",
            "follower__username"
        )

        data = [
            {
                "id": f["follower__id"],
                "username": f["follower__username"]
            }
            for f in followers
        ]

        return Response(data)

    # -------------------- FOLLOWING LIST --------------------
    @action(detail=False, methods=['GET'])
    def following(self, request):
        """
        Return users the logged-in user follows.
        URL: GET /api/follows/following/
        """
        user = request.user
        following = user.following.all().values(
            "following__id",
            "following__username"
        )

        data = [
            {
                "id": f["following__id"],
                "username": f["following__username"]
            }
            for f in following
        ]

        return Response(data)

    # -------------------- FOLLOW/UNFOLLOW STATS --------------------
    @action(detail=False, methods=['GET'])
    def stats(self, request):
        """
        Returns follower and following counts for logged-in user.
        URL: GET /api/follows/stats/
        """
        user = request.user
        return Response({
            "followers_count": user.followers.count(),
            "following_count": user.following.count()
        })
