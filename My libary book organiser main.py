print("--- PART 1: BOOK LIST & OPERATIONS ---")

books = ["To Kill a Mockingbird", "1984", "The Great Gatsby", "The Catcher in the Rye", "Moby Dick"]
print("Initial Book List:", books)

print("\nFirst book (Index 0):", books[0])
print("Last book (Index -1):", books[-1])
print("First 3 books (Slicing):", books[:3])

books.append("Pride and Prejudice")
print("\nAfter adding a book (.append):", books)

books.remove("Moby Dick")
print("After removing 'Moby Dick' (.remove):", books)

books.sort()
print("After sorting alphabetically (.sort):", books)

books.reverse()
print("After reversing list order (.reverse):", books)

print("-" * 50)

print("\n--- PART 2: LIBRARIAN DETAILS (DICTIONARY) ---")

librarian = {
    "name": "Sarah Connor",
    "section": "Fiction & Literature",
    "experience_years": 5
}
print("Initial Librarian Details:", librarian)

print("\nLibrarian Name:", librarian["name"])
print("Shift Details (.get):", librarian.get("shift", "Day Shift"))

librarian["experience_years"] = 6
librarian["email"] = "sarah.c@library.org"
print("\nUpdated Librarian Details:", librarian)

librarian.pop("section")
print("After removing 'section' (.pop):", librarian)

print("-" * 50)

print("\n--- PART 3: BOOK DIRECTORY (DICT + ZIP) ---")

book_ids = [101, 102, 103, 104]
book_titles = ["The Hobbit", "Fahrenheit 451", "Brave New World", "Animal Farm"]

book_directory = dict(zip(book_ids, book_titles))
print("Zipped Book Directory:", book_directory)

search_id = 103
print(f"Book with ID {search_id}:", book_directory[search_id])