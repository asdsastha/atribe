Brief
Problem statement
A campus library lends three kinds of items: books, magazines and DVDs. Staff need a program that stores the items, lets members borrow and return them, and refuses invalid actions with clear messages instead of crashing.

Your program must:

Model each item type as its own class, sharing common behaviour through a parent class.

Calculate a late fee that differs per item type (books Rs 2/day, magazines Rs 1/day, DVDs Rs 5/day).

Keep an item's availability and a member's borrowed list private, changed only through methods.

Handle bad input (item already borrowed, borrow limit reached, returning something not borrowed) with exceptions.

Run a short demo in main.py that exercises every feature and prints readable output.


Learning objectives
Each part of the brief maps to a topic from class, so you can revise as you go.


Step-by-step tasks
Work in order and run your code after every step. Each step ends with a checkpoint to confirm it works.

Set up the project.

Create a folder library_manager with main.py and models.py.

Paste the starter code into the matching files.

Checkpoint: python3 main.py runs without errors (on Windows, python main.py).

Build the abstract parent LibraryItem in models.py.

Constructor takes title and item_id; store a private __available = True.

Add a class attribute total_items that increases by 1 in init.

Add is_available(), mark_borrowed() and mark_returned().

Declare late_fee(self, days_late) with @abstractmethod.

Checkpoint: LibraryItem("x", 1) raises a TypeError because the class is abstract.

Create the three child classes.

Book (extra author), Magazine (extra issue_number), DVD (extra duration_minutes).

Each calls super().__init__(title, item_id) and implements late_fee() with its own daily rate.

Add a describe() method to each that returns a one-line description (see Book).

Checkpoint: print(Book("Python 101", 1, "A. Rao").describe()) shows a readable line, and LibraryItem.total_items goes up with each object.

Build the Member class.

Constructor: name, member_id, max_items=3 (default argument); private __borrowed = [].

borrow(item) raises a ValueError with a clear message if the item is taken, or if the limit is reached.

return_item(item, days_late=0) raises a ValueError if the item is not on the member's list, otherwise returns the fee.

borrowed_titles() returns a list of titles without exposing __borrowed.

Checkpoint: borrowing a 4th item, or the same item twice, raises a ValueError with the right message.

Show polymorphism and error handling in main.py.

Create 2 members and one of each item type.

Loop over a mixed list of items and print late_fee(3) for each, with no if on the type.

Wrap borrow and return calls in try / except ValueError as e and print friendly messages.

Checkpoint: the output shows fees of Rs 6, Rs 3 and Rs 15 for 3 days late.

Prove encapsulation and write the reflection.

Try item.__available from outside the class and note the AttributeError; then read availability properly with is_available().

In README.md, answer the three questions in the deliverables section.

Starter code
Copy each file as given, then replace every TODO yourself. Book is fully written as a worked example for the other two item types.


models.py
# models.py
from abc import ABC, abstractmethod
class LibraryItem(ABC):
    total_items = 0  # class attribute, shared by every item
    def init(self, title, item_id):
        self.title = title
        self.item_id = item_id
        self.__available = True              # private
        LibraryItem.total_items += 1         # update the class attribute via the class name
    def is_available(self):
        return self.__available
    def mark_borrowed(self):
        pass  # TODO: set __available to False
    def mark_returned(self):
        pass  # TODO: set __available to True
    @abstractmethod
    def late_fee(self, days_late):
        pass  # every child class must implement this
class Book(LibraryItem):
    DAILY_RATE = 2
    def init(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author
    def late_fee(self, days_late):
        return days_late * self.DAILY_RATE
    def describe(self):
        return f"Book: {self.title} by {self.author} (ID {self.item_id})"
# TODO: class Magazine(LibraryItem): rate 1, extra field issue_number
# TODO: class DVD(LibraryItem): rate 5, extra field duration_minutes
class Member:
    def init(self, name, member_id, max_items=3):
        self.name = name
        self.member_id = member_id
        self.max_items = max_items
        self.__borrowed = []                 # private list of items
    def borrow(self, item):
        # TODO: raise ValueError (with a message) if the item is not available
        # TODO: raise ValueError (with a message) if the limit is reached
        # TODO: mark the item borrowed and add it to the list
        pass
    def return_item(self, item, days_late=0):
        # TODO: raise ValueError (with a message) if the item is not in the list
        # TODO: mark returned, remove from list, return item.late_fee(days_late)
        pass
    def borrowed_titles(self):
        return [item.title for item in self.__borrowed]
main.py
# main.py
from models import Book, Member  # TODO: also import Magazine, DVD
book = Book("Python 101", 1, "A. Rao")
# TODO: create one Magazine and one DVD
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)
# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)
# 2. TODO: trigger the borrow-limit error and the not-borrowed error, catching each
# 3. Polymorphism: one loop, no type checks
items = [book]  # TODO: add the magazine and the DVD
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))
# 4. Class attribute shared by all objects
print("Total items created:", Book.total_items)


Submission guidelines
Submit one folder, or a GitHub repository link, containing:

models.py and main.py, all completed and runnable with python3 main.py.

output.txt with the full console output of your final run.

README.md answering these three questions in 2–3 sentences each:

Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

What happens when you read item.__available from outside the class, and why do we use is_available() instead?

What is the difference between LibraryItem.total_items and self.title?

The code must run on Python 3.12 or later with no external packages