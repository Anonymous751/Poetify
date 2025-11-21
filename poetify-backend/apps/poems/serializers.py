from rest_framework import serializers
from .models import Poem, Tag, Category, Like, Comment, CollectionItem, Collection
from apps.users.serializers import UserSerializer

# ---------- POETRY SYSTEM ----------
class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class PoemSerializer(serializers.ModelSerializer):
    # -------------------------------------------
    # WRITE-ONLY INPUT FIELD:
    # User sends tags as ["romantic", "sad"]
    # (These are strings, not IDs)
    # -------------------------------------------
    tags = serializers.ListField(
        child=serializers.CharField(),
        write_only=True
    )

    # -------------------------------------------
    # READ-ONLY OUTPUT FIELD:
    # Return tags as a list of strings in response
    # This is shown in GET requests
    # -------------------------------------------
    tags_list = serializers.SerializerMethodField(read_only=True)

    # -------------------------------------------
    # User can send category as a string:
    # Example: "love"
    # This is also write-only
    # -------------------------------------------
    category = serializers.CharField(write_only=True, required=False, allow_blank=True)

    # -------------------------------------------
    # Return category name in response
    # -------------------------------------------
    category_name = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Poem
        fields = [
            "id", "author", "title", "content", "language",
            "tags", "tags_list",
            "category", "category_name",
            "is_published", "is_featured",
            "likes_count", "views_count",
            "created_at", "updated_at"
        ]
        # User cannot send author, likes_count, views_count
        read_only_fields = ["author", "likes_count", "views_count"]

    # ------------------ CREATE ------------------
    def create(self, validated_data):
        # Extract tags list from input
        tags = validated_data.pop("tags", [])

        # Extract category string
        category_name = validated_data.pop("category", None)

        # Create the poem WITHOUT tags/category first
        poem = Poem.objects.create(**validated_data)

        # ----- Handle tags -----
        tag_objs = []
        for tag_name in tags:
            # Auto-create tag if it does not exist
            tag_obj, created = Tag.objects.get_or_create(name=tag_name)
            tag_objs.append(tag_obj)

        # Assign all tags to the poem
        poem.tags.set(tag_objs)

        # ----- Handle category -----
        if category_name:
            category_obj, _ = Category.objects.get_or_create(name=category_name)
            poem.category = category_obj
            poem.save()

        return poem

    # ------------------ UPDATE ------------------
    def update(self, instance, validated_data):
        # Only update tags if user sends them
        tags = validated_data.pop("tags", None)

        # Only update category if user sends it
        category_name = validated_data.pop("category", None)

        # Update the normal fields (title, content, etc.)
        instance = super().update(instance, validated_data)

        # Update tags (replace old tags completely)
        if tags is not None:
            tag_objs = []
            for tag_name in tags:
                tag_obj, _ = Tag.objects.get_or_create(name=tag_name)
                tag_objs.append(tag_obj)
            instance.tags.set(tag_objs)

        # Update or create category
        if category_name is not None:
            category_obj, _ = Category.objects.get_or_create(name=category_name)
            instance.category = category_obj
            instance.save()

        return instance

    # ------------------ RESPONSE FIELDS ------------------
    def get_tags_list(self, obj):
        # Return list of tag names instead of objects
        return [tag.name for tag in obj.tags.all()]

    def get_category_name(self, obj):
        # Return category name if exists
        return obj.category.name if obj.category else None

class LikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = '__all__'

class CommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Comment
        fields = ["id", "user", "content", "created_at"]
        read_only_fields = ["user", "created_at"]

class CollectionSerializer(serializers.ModelSerializer):
    items = serializers.SerializerMethodField()

    class Meta:
        model = Collection
        fields = '__all__'

    def get_items(self, obj):
        return CollectionItemSerializer(obj.items.all(), many=True).data

class CollectionItemSerializer(serializers.ModelSerializer):
    poem = PoemSerializer(read_only=True)

    class Meta:
        model = CollectionItem
        fields = '__all__'