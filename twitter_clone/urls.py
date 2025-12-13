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
        <h1>Mini Twitter API – Dokumentacija</h1>

        <h2>Korisnici (Users)</h2>
        <ul>
            <li>GET /api/users/ – lista svih korisnika</li>
            <li>GET /api/users/{id}/ – detalji korisnika</li>
            <li>GET /api/users/{id}/tweets/ – tweetovi korisnika</li>
            <li>POST /api/users/{id}/follow/ – follow korisnika</li>
        </ul>

        <h2>Tweetovi (Tweets)</h2>
        <ul>
            <li>GET /api/tweets/ – lista svih tweetova</li>
            <li>POST /api/tweets/ – kreiranje tweeta (content)</li>
            <li>PUT /api/tweets/{id}/ – uređivanje vlastitog tweeta</li>
            <li>DELETE /api/tweets/{id}/ – brisanje tweeta (admin ili autor)</li>
        </ul>

        <h2>Lajkovi (Likes)</h2>
        <ul>
            <li>POST /api/tweets/{id}/like/ – lajkaj tweet</li>
            <li>POST /api/tweets/{id}/unlike/ – makni lajk</li>
            <li>GET /api/tweets/{id}/liked-by/ – korisnici koji su lajkali tweet</li>
        </ul>

        <h2>Odgovori (Replies)</h2>
        <ul>
            <li>GET /api/tweets/{id}/replies/ – odgovori na tweet</li>
        </ul>
    """)

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
