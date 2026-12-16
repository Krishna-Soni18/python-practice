import sqlite3

# Connect to database (creates if not exists)
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER,
    available INTEGER DEFAULT 1
)
""")
conn.commit()


def add_book(title, author, year):
    cursor.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", (title, author, year))
    conn.commit()
    print("✅ Book added successfully!")


def view_books():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    print("\n📚 Books in Library:")
    for book in books:
        status = "Available" if book[4] == 1 else "Issued"
        print(f"ID: {book[0]} | {book[1]} by {book[2]} ({book[3]}) - {status}")


def search_books(keyword):
    cursor.execute("SELECT * FROM books WHERE title LIKE ? OR author LIKE ?", (f"%{keyword}%", f"%{keyword}%"))
    results = cursor.fetchall()
    print("\n🔍 Search Results:")
    for book in results:
        status = "Available" if book[4] == 1 else "Issued"
        print(f"ID: {book[0]} | {book[1]} by {book[2]} ({book[3]}) - {status}")


def issue_book(book_id):
    cursor.execute("UPDATE books SET available = 0 WHERE id = ? AND available = 1", (book_id,))
    if cursor.rowcount == 0:
        print("❌ Book not available or already issued.")
    else:
        conn.commit()
        print("📖 Book issued successfully!")


def return_book(book_id):
    cursor.execute("UPDATE books SET available = 1 WHERE id = ?", (book_id,))
    conn.commit()
    print("✅ Book returned successfully!")


def delete_book(book_id):
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    print("🗑️ Book deleted successfully!")


# ----------- MAIN MENU -----------
while True:
    print("\n===== 📚 Library Menu =====")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        t = input("Enter title: ")
        a = input("Enter author: ")
        y = int(input("Enter year: "))
        add_book(t, a, y)

    elif choice == "2":
        view_books()

    elif choice == "3":
        k = input("Enter keyword (title/author): ")
        search_books(k)

    elif choice == "4":
        i = int(input("Enter Book ID to issue: "))
        issue_book(i)

    elif choice == "5":
        i = int(input("Enter Book ID to return: "))
        return_book(i)

    elif choice == "6":
        i = int(input("Enter Book ID to delete: "))
        delete_book(i)

    elif choice == "7":
        print("👋 Exiting Library System...")
        break

    else:
        print("❌ Invalid choice, try again.")
