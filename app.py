from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data
books = [
    {"id": 1, "title": "1984", "author": "George Orwell"},
    {"id": 2, "title": "To Kill a Mockingbird", "author": "Harper Lee"}
]

@app.route("/", methods=["GET"])
def index():
    return jsonify({"message": "Hello World - Welcome to the Flask API!"})

@app.route("/data", methods=["GET"])
def get_books():
    return jsonify(books)

@app.route("/data/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    if book:
        return jsonify(book)
    return jsonify({"error": "Book not found"}), 404

@app.route("/data", methods=["POST"])
def add_book():
    new_book = request.get_json()
    if not new_book or "title" not in new_book or "author" not in new_book:
        return jsonify({"error": "Invalid book data"}), 400
    
    new_book["id"] = max(b["id"] for b in books) + 1 if books else 1
    books.append(new_book)
    return jsonify({"message": "Book added successfully", "book": new_book}), 201

if __name__ == "__main__":
    # When running locally without gunicorn
    app.run(host="0.0.0.0", port=5000)
