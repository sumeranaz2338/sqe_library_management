
import pytest
from src.api.app import app, books, members


@pytest.fixture(autouse=True)
def reset_data():
    books.clear()
    members.clear()
    yield
    books.clear()
    members.clear()


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def add_sample_book(client, isbn="978001", copies=3):
    return client.post("/books", json={
        "title": "Software Testing",
        "isbn": isbn,
        "author": "John Smith",
        "copies": copies
    })


# Positive API tests

def test_add_book(client):
    response = add_sample_book(client)
    assert response.status_code == 201
    assert response.json["title"] == "Software Testing"


def test_get_book(client):
    add_sample_book(client)
    response = client.get("/books/978001")
    assert response.status_code == 200
    assert response.json["isbn"] == "978001"


def test_borrow_book(client):
    add_sample_book(client)
    response = client.post(
        "/members/101/borrow", json={"isbn": "978001"}
    )
    assert response.status_code == 200
    assert books["978001"]["available_copies"] == 2


def test_return_book(client):
    add_sample_book(client)
    client.post("/members/101/borrow", json={"isbn": "978001"})
    response = client.post(
        "/members/101/return", json={"isbn": "978001"}
    )
    assert response.status_code == 200
    assert books["978001"]["available_copies"] == 3


def test_get_fines(client):
    response = client.get("/members/101/fines")
    assert response.status_code == 200
    assert response.json["fines"] == 0


# Negative and boundary tests

def test_unknown_isbn_returns_404(client):
    response = client.get("/books/unknown")
    assert response.status_code == 404


def test_borrow_when_no_copies_returns_400(client):
    add_sample_book(client, copies=0)
    response = client.post(
        "/members/101/borrow", json={"isbn": "978001"}
    )
    assert response.status_code == 400
    assert response.json["error"] == "No copies available"


def test_missing_title_returns_descriptive_error(client):
    response = client.post("/books", json={
        "isbn": "978002",
        "author": "John Smith",
        "copies": 2
    })
    assert response.status_code == 400
    assert "title" in response.json["error"]


def test_sixth_book_borrow_is_rejected(client):
    for number in range(1, 7):
        add_sample_book(
            client, isbn=f"97800{number}", copies=1
        )

    for number in range(1, 6):
        response = client.post(
            "/members/101/borrow",
            json={"isbn": f"97800{number}"}
        )
        assert response.status_code == 200

    response = client.post(
        "/members/101/borrow",
        json={"isbn": "978006"}
    )
    assert response.status_code == 400
    assert response.json["error"] == "Member borrowing limit reached"


# Response schema test

def test_book_response_schema(client):
    add_sample_book(client)
    response = client.get("/books/978001")

    assert response.status_code == 200
    assert set(response.json.keys()) == {
        "title", "isbn", "author", "available_copies"
    }
