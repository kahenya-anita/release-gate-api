def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_live_post_reports_published(client):
    response = client.get("/posts/41/status")
    assert response.status_code == 200
    assert response.json()["status"] == "published"


def test_unknown_post_returns_404(client):
    response = client.get("/posts/999/status")
    assert response.status_code == 404
