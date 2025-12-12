from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from users.views import UserViewSet
from tweets.views import TweetViewSet
from django.http import HttpResponse

router = routers.DefaultRouter()
router.register(r'users', UserViewSet, basename='users')
router.register(r'tweets', TweetViewSet)

def home(request):
    return HttpResponse("""
        <h1>API Dokumentacija</h1>
        <ul>
            <li>GET /api/users/</li>
            <li>GET /api/users/{id}/</li>
            <li>GET /api/users/{id}/tweets/</li>
            <li>GET /api/tweets/</li>
            <li>POST /api/tweets/ (content)</li>
            <li>PUT /api/tweets/{id}/</li>
            <li>DELETE /api/tweets/{id}/</li>
        </ul>
    """)

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
