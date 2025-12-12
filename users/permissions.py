from rest_framework.permissions import BasePermission

class TweetPermission(BasePermission):
    def has_permission(self, request, view):
        # all signed in users have permision
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        # admin can do anything
        if request.user.is_superuser:
            return True

        # anyone can GET & POST (like/unlike)
        if request.method == 'GET' or request.method == 'POST':
            return True

        # only author can edit his post or delete
        if request.method in ['PUT', 'PATCH', 'DELETE']:
            return obj.author == request.user

        return False
