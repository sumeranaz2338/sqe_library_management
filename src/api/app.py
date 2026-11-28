
from flask import Flask, jsonify, request, render_template
from threading import Lock
import time

app = Flask(__name__, template_folder="../webapp/templates")

books = {}
members = {}
lock = Lock()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/books", methods=["GET"])
def list_books():
    return jsonify(list(books.values())), 200


@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json(silent=True) or {}

    required = ["title", "isbn", "author", "copies"]
    for field in required:
        if field not in data or data[field] in ("", None):
            return jsonify({"error": f"{field} is required"}), 400

    try:
        copies = int(data["copies"])
        if copies < 0:
            raise ValueError
    except (ValueError, TypeError):
        return jsonify({"error": "copies must be a non-negative integer"}), 400

    isbn = str(data["isbn"])

    if isbn in books:
        return jsonify({"error": "Book already exists"}), 409

    books[isbn] = {
        "title": str(data["title"]),
        "isbn": isbn,
        "author": str(data["author"]),
        "available_copies": copies
    }

    return jsonify(books[isbn]), 201


@app.route("/books/<isbn>", methods=["GET"])
def get_book(isbn):
    book = books.get(isbn)

    if book is None:
        return jsonify({"error": "Book not found"}), 404

    return jsonify(book), 200


@app.route("/members/<member_id>/borrow", methods=["POST"])
def borrow_book(member_id):
    data = request.get_json(silent=True) or {}
    isbn = str(data.get("isbn", ""))

    with lock:
        book = books.get(isbn)

        if book is None:
            return jsonify({"error": "Book not found"}), 404

        borrowed = members.setdefault(member_id, [])

        if len(borrowed) >= 5:
            return jsonify({"error": "Member borrowing limit reached"}), 400

        if book["available_copies"] <= 0:
            return jsonify({"error": "No copies available"}), 400

        # Lab 13: artificial delay for Selenium wait experiment
        time.sleep(1)

        book["available_copies"] -= 1
        borrowed.append(isbn)

    return jsonify({"message": "Book borrowed successfully"}), 200


@app.route("/members/<member_id>/return", methods=["POST"])
def return_book(member_id):
    data = request.get_json(silent=True) or {}
    isbn = str(data.get("isbn", ""))

    with lock:
        borrowed = members.get(member_id, [])

        if isbn not in borrowed:
            return jsonify({
                "error": "Book was not borrowed by this member"
            }), 400

        borrowed.remove(isbn)
        books[isbn]["available_copies"] += 1

    return jsonify({"message": "Book returned successfully"}), 200


@app.route("/members/<member_id>/fines", methods=["GET"])
def get_fines(member_id):
    return jsonify({"member_id": member_id, "fines": 0}), 200


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
