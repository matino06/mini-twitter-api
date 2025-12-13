from rest_framework import serializers
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    follower_count = serializers.IntegerField(source='following.count', read_only=True)
    following_count = serializers.IntegerField(source='follower.count', read_only=True)
    
    class Meta:
        model = User
        fields = ['id', 'username', 'follower_count', 'following_count']
