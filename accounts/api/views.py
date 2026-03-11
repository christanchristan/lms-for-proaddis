from rest_framework import generics
from django.contrib.auth import get_user_model

from .serializers import UserSerializer


from django.http import JsonResponse


User = get_user_model()

def toggle_status(request, user_id):

    user = User.objects.get(id=user_id)

    user.is_active = not user.is_active
    user.save()

    return JsonResponse({"status": user.is_active})




def toggle_approval(request, user_id):

    user = User.objects.get(id=user_id)

    user.is_approved = not user.is_approved
    user.save()

    return JsonResponse({"status": user.is_approved})


class UserListAPIView(generics.ListAPIView):
    lookup_field = "id"
    serializer_class = UserSerializer

    def get_queryset(self):
        queryset = get_user_model().objects.all()
        query = self.request.GET.get("q")
        if query is not None:
            queryset = queryset.filter(username__iexact=q)
        return queryset


class UserDetailView(generics.RetrieveAPIView):
    User = get_user_model()
    lookup_field = "id"
    queryset = User.objects.all()
    model = User
