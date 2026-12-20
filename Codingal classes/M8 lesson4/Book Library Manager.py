import json
import csv

# 1. Store 15 books as a list of dictionaries
books = [
    {"title": "Dune", "author": "Frank Herbert", "genre": "Sci-Fi", "year": 1965, "rating": 4.5},
    {"title": "Neuromancer", "author": "William Gibson", "genre": "Sci-Fi", "year": 1984, "rating": 4.0},
    {"title": "Ender's Game", "author": "Orson Scott Card", "genre": "Sci-Fi", "year": 1985, "rating": 4.4},
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "genre": "Fantasy", "year": 1937, "rating": 4.7},
    {"title": "Mistborn", "author": "Brandon Sanderson", "genre": "Fantasy", "year": 2006, "rating": 4.6},
    {"title": "A Wizard of Earthsea", "author": "Ursula K. Le Guin", "genre": "Fantasy", "year": 1968, "rating": 4.1},
    {"title": "Gone Girl", "author": "Gillian Flynn", "genre": "Mystery", "year": 2012, "rating": 4.1},
    {"title": "The Big Sleep", "author": "Raymond Chandler", "genre": "Mystery", "year": 1939, "rating": 3.9},
    {"title": "And Then There Were None", "author": "Agatha Christie", "genre": "Mystery", "year": 1939, "rating": 4.3},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "genre": "History", "year": 2011, "rating": 4.4},
    {"title": "Guns, Germs, and Steel", "author": "Jared Diamond", "genre": "History", "year": 1997, "rating": 4.0},
    {"title": "The Silk Roads", "author": "Peter Frankopan", "genre": "History", "year": 2015, "rating": 4.2},
    {"title": "Pride and Prejudice", "author": "Jane Austen", "genre": "Romance", "year": 1813, "rating": 4.6},
    {"title": "Outlander", "author": "Diana Gabaldon", "genre": "Romance", "year": 1991, "rating": 4.2},
    {"title": "Me Before You", "author": "Jojo Moyes", "genre": "Romance", "year": 2012, "rating": 4.3},
]

# 2. Write and read JSON
with open("library.json", "w") as f:
    json.dump(books, f, indent=2)

with open("library.json", "r") as f:
    books = json.load(f)

print("Loaded", len(books), "books from library.json")

# 3. Filter with a list comprehension (rating 4.4 or higher)
top_books = [b["title"] for b in books if b["rating"] >= 4.4]
print("Top rated:", top_books)

# 4. Aggregate by genre using a dictionary loop
results = {}
for b in books:
    genre = b["genre"]
    results[genre] = results.get(genre, 0) + 1
print("Books per genre:", results)

# 5. Sort using sorted() with a lambda key
by_year = sorted(books, key=lambda b: b["year"])
print("Oldest book:", by_year[0]["title"])

# 6. Export to CSV with DictWriter
with open("library_export.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "author", "genre", "year", "rating"])
    writer.writeheader()
    writer.writerows(books)

# 7. max() and min() with a key function
best = max(books, key=lambda b: b["rating"])
worst = min(books, key=lambda b: b["rating"])
print("Highest rated:", best["title"])
print("Lowest rated:", worst["title"])