
import pytest

from app.app import app


# ==========================================
# TEST CONFIGURATION
# ==========================================

APP_VERSION = "1.1.0"
APP_NAME = "Department Information Portal"
SUPPORT_CONTACT = "support@example.com"

EXPECTED_HEALTH_RESPONSE = {
    "status": "healthy",
    "version": APP_VERSION,
}

EXPECTED_INFO_RESPONSE = {
    "status": "operational",
    "version": APP_VERSION,
    "app_name": APP_NAME,
    "environment": "production",
    "support_contact": SUPPORT_CONTACT,
}


# ==========================================
# PYTEST FIXTURES
# ==========================================

@pytest.fixture
def client():
    """
    Create a Flask test client.

    This allows us to test application routes
    without starting a real web server.
    """
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


# ==========================================
# HOMEPAGE TESTS
# ==========================================

def test_homepage_returns_success(client):
    response = client.get("/")

    assert response.status_code == 200


def test_homepage_contains_application_name(client):
    response = client.get("/")

    assert b"Department Information Service" in response.data


def test_homepage_contains_support_contact(client):
    response = client.get("/")

    assert SUPPORT_CONTACT.encode() in response.data


def test_homepage_displays_application_version(client):
    response = client.get("/")

    assert f"Application Version:</strong> {APP_VERSION}".encode() in response.data


def test_homepage_returns_html(client):
    response = client.get("/")

    assert response.content_type.startswith("text/html")


# ==========================================
# HEALTH ENDPOINT TESTS
# ==========================================

def test_health_returns_success(client):
    response = client.get("/health")

    assert response.status_code == 200


def test_health_returns_json(client):
    response = client.get("/health")

    assert response.is_json


def test_health_response_structure(client):
    response = client.get("/health")

    assert response.json == EXPECTED_HEALTH_RESPONSE


def test_health_status_is_healthy(client):
    response = client.get("/health")

    assert response.json["status"] == "healthy"


def test_health_version_is_correct(client):
    response = client.get("/health")

    assert response.json["version"] == APP_VERSION


# ==========================================
# APPLICATION INFO ENDPOINT TESTS
# ==========================================

def test_info_returns_success(client):
    response = client.get("/info")

    assert response.status_code == 200


def test_info_returns_json(client):
    response = client.get("/info")

    assert response.is_json


def test_info_contains_expected_application_data(client):
    response = client.get("/info")

    for key, expected_value in EXPECTED_INFO_RESPONSE.items():
        assert response.json[key] == expected_value


def test_info_contains_uptime(client):
    response = client.get("/info")

    assert "uptime_seconds" in response.json


def test_info_uptime_is_integer(client):
    response = client.get("/info")

    assert isinstance(response.json["uptime_seconds"], int)


def test_info_uptime_is_not_negative(client):
    response = client.get("/info")

    assert response.json["uptime_seconds"] >= 0


# ==========================================
# ERROR HANDLING TESTS
# ==========================================

def test_unknown_page_returns_404(client):
    response = client.get("/unknown")

    assert response.status_code == 404


def test_unknown_api_endpoint_returns_404(client):
    response = client.get("/api/unknown")

    assert response.status_code == 404


# ==========================================
# HTTP METHOD TESTS
# ==========================================

@pytest.mark.parametrize("method", ["POST", "PUT", "PATCH", "DELETE"])
def test_health_rejects_unsupported_methods(client, method):
    response = client.open("/health", method=method)

    assert response.status_code == 405


@pytest.mark.parametrize("method", ["POST", "PUT", "PATCH", "DELETE"])
def test_info_rejects_unsupported_methods(client, method):
    response = client.open("/info", method=method)

    assert response.status_code == 405


# ==========================================
# APPLICATION CONSISTENCY TESTS
# ==========================================

def test_application_version_is_consistent(client):
    homepage = client.get("/")
    health = client.get("/health")
    info = client.get("/info")

    assert homepage.status_code == 200
    assert health.json["version"] == APP_VERSION
    assert info.json["version"] == APP_VERSION


def test_health_and_info_endpoints_are_operational(client):
    health = client.get("/health")
    info = client.get("/info")

    assert health.status_code == 200
    assert info.status_code == 200

    assert health.json["status"] == "healthy"
    assert info.json["status"] == "operational"

