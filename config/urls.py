from django.http import JsonResponse
from django.urls import path

from posts.views import post_status


def health(_request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("health", health),
    path("posts/<str:post_id>/status", post_status),
]
