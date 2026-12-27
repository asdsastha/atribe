from models import LibraryItem, Book, Magazine, DVD, Member


def section(title):
    print(f"\n=== {title} ===")


def main():
    section("1. Creating items and members")
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Tech Monthly", 2, 42)
    dvd = DVD("Inception", 3, 148)

    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    for item in (book, magazine, dvd):
        print("Created:", item.describe())
    print(
        f"Members: {alice.name} (limit {alice.max_items}), "
        f"{bob.name} (limit {bob.max_items})"
    )

    section("2. Borrowing (and the 'already borrowed' error)")
    try:
        alice.borrow(book)
        print("Alice borrowed:", book.describe())
    except ValueError as e:
        print("Could not borrow:", e)

    try:
        bob.borrow(book)
    except ValueError as e:
        print("Could not borrow:", e)

    section("3. Borrow limit reached")
    try:
        bob.borrow(magazine)
    except ValueError as e:
        print("Could not borrow:", e)

    try:
        bob.borrow(dvd)
    except ValueError as e:
        print("Could not borrow:", e)

    section("4. Returning something not borrowed")
    try:
        alice.return_item(magazine)
    except ValueError as e:
        print("Could not return:", e)

    section("5. Borrowing something that is not a library item")
    try:
        alice.borrow("a random string")
    except TypeError as e:
        print("Could not borrow:", e)

    section("6. Current borrowed lists")
    print(alice.borrowed_titles())
    print(bob.borrowed_titles())

    section("7. Returning late (fee calculated)")
    try:
        fee = alice.return_item(book, days_late=3)
        print(f"Alice paid Rs {fee}")
    except ValueError as e:
        print("Could not return:", e)
    print("Book available again?", book.is_available())

    section("8. Polymorphism: one loop, no type checks")
    items = [book, magazine, dvd]
    for item in items:
        print(f"{item.describe():35} -> late fee for 3 days: ₹ {item.late_fee(3)}")

    section("9. Encapsulation")
    try:
        print(book.__available)
    except AttributeError as e:
        print("AttributeError:", e)
    print("Proper way -> book.is_available():", book.is_available())

    section("10. Class attribute shared by all objects")
    print("Total items created:", LibraryItem.total_items)
    print("Same value via Book:", Book.total_items, "| via an instance:", dvd.total_items)


if __name__ == "__main__":
    main()
