from rest_framework import viewsets
from .models import Tweet
from .serializers import TweetSerializer
from users.permissions import TweetPermission
from rest_framework.decorators import action
from rest_framework.response import Response
from users.serializers import UserSerializer


class TweetViewSet(viewsets.ModelViewSet):
    queryset = Tweet.objects.all()
    serializer_class = TweetSerializer
    permission_classes = [TweetPermission]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
        
    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        tweet = self.get_object()
        tweet.likes.add(request.user)
        return Response({'message': 'Tweet liked'})
    
    @action(detail=True, methods=['post'])
    def unlike(self, request, pk=None):
        tweet = self.get_object()
        tweet.likes.remove(request.user)
        return Response({'message': 'Tweet unliked'})
    
    @action(detail=True, methods=['get'])
    def replies(self, request, pk=None):
        tweet = self.get_object()
        replies = tweet.replies.all()
        serializer = TweetSerializer(replies, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'], url_path='liked-by')
    def liked_by(self, request, pk=None):
        tweet = self.get_object()
        users_who_liked = tweet.likes.all()
        
        serializer = UserSerializer(
            users_who_liked, 
            many=True,
            context={'request': request}
        )
        
        return Response(serializer.data)
