from datetime import datetime, timedelta, timezone
from tests.conftest import TestingSessionLocal
from app.models import URL
def test_create_url(client):

    response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://example.com/"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["original_url"] == "https://example.com/"
    assert len(data["short_code"]) == 6
    assert data["click_count"] == 0
    assert data["id"] is not None

def test_create_url_invalid_input(client):

    response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "not-a-valid-url"
        }
    )

    assert response.status_code == 422


def test_get_url_details(client):

    # First, create a short URL
    create_response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://example.com/"
        }
    )

    short_code = create_response.json()["short_code"]

    # Now, retrieve its details
    response = client.get(
        f"/api/v1/urls/{short_code}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["short_code"] == short_code
    assert data["original_url"] == "https://example.com/"
    assert data["click_count"] == 0

def test_get_nonexistent_url(client):

    response = client.get(
        "/api/v1/urls/doesnotexist"
    )

    assert response.status_code == 404

    assert response.json()["detail"] == "Short URL not found"

def test_redirect_url(client):

    # Create a short URL
    create_response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://example.com/"
        }
    )

    short_code = create_response.json()["short_code"]

    # Request the redirect
    response = client.get(
        f"/{short_code}",
        follow_redirects=False
    )

    assert response.status_code == 307

    assert response.headers["location"] == "https://example.com/"

def test_click_count_increments(client):

    # Create a short URL
    create_response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://example.com/"
        }
    )

    short_code = create_response.json()["short_code"]

    # Check initial click count
    details_response = client.get(
        f"/api/v1/urls/{short_code}"
    )

    assert details_response.json()["click_count"] == 0

    # Visit the short URL
    redirect_response = client.get(
        f"/{short_code}",
        follow_redirects=False
    )

    assert redirect_response.status_code == 307

    # Check updated click count
    updated_response = client.get(
        f"/api/v1/urls/{short_code}"
    )

    assert updated_response.json()["click_count"] == 1


def test_expired_url(client, db_session):

    expired_url = URL(
        original_url="https://example.com/",
        short_code="expired",
        expires_at=datetime.now(timezone.utc) - timedelta(days=1)
    )

    db_session.add(expired_url)
    db_session.commit()

    response = client.get(
        "/expired",
        follow_redirects=False
    )

    assert response.status_code == 410

    assert response.json()["detail"] == "This short URL has expired"


