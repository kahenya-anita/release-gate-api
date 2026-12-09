def test_approved_post_reports_published(client):
    response = client.get("/posts/42/status")
    assert response.status_code == 200
    assert response.json()["status"] == "published"
