from rest_framework import viewsets
from django.contrib.auth.models import User
from .serializers import UserSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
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
    
    
