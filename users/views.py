from rest_framework import viewsets
from django.contrib.auth.models import User
from .models import Follow
from .serializers import UserSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from tweets.serializers import TweetSerializer

class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @action(detail=True, methods=['get'])
    def tweets(self, request, pk=None):
        user = self.get_object()
        qs = user.tweets.all()
        serializer = TweetSerializer(qs, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def follow(self, request, pk=None):
        follower = self.get_object()
        following = request.user
        
        if follower == following:
            return Response(
                {'error': 'You cannot follow yourself'},
                status=status.HTTP_400_BAD_REQUEST
            )

        Follow.objects.get_or_create(
            follower=follower,
            following=following
        )
        
        return Response({'message': f'You are now following {following}'})
