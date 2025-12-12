from rest_framework import serializers
from .models import Tweet

class TweetSerializer(serializers.ModelSerializer):
    likes_count = serializers.IntegerField(source='likes.count', read_only=True)
    comments_count = serializers.IntegerField(source='replies.count', read_only=True)

    class Meta:
        model = Tweet
        fields = ['id', 'author', 'content', 'created_at', 'likes_count', 'parent', 'comments_count']
        read_only_fields = ['author', 'created_at']
