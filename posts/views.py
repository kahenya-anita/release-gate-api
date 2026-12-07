from django.http import JsonResponse

from posts.status import map_status

POSTS = {
    "41": {"id": "41", "title": "Release notes for March", "review_state": "live"},
    "42": {"id": "42", "title": "How we test our API", "review_state": "approved"},
}


def post_status(_request, post_id):
    post = POSTS.get(post_id)
    if post is None:
        return JsonResponse({"error": "post not found"}, status=404)
    return JsonResponse(
        {
            "post_id": post["id"],
            "status": map_status(post["review_state"]),
        }
    )
