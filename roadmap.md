# Campus Library Manager: Roadmap

A Python 3.12+ console program (no external packages) that stores library items (books, magazines, DVDs), lets members borrow and return them, works out late fees per item type, and rejects invalid actions with clear messages instead of crashing.

**Topics covered:** inheritance, abstract classes, polymorphism, encapsulation (name mangling), class vs instance attributes, default arguments, exceptions.

---

## Final deliverables

```
library_manager/
├── models.py      # LibraryItem (abstract), Book, Magazine, DVD, Member
├── main.py        # demo that exercises every feature
├── output.txt     # full console output of the final run
└── README.md      # answers to the 3 reflection questions
```

---

## Known issue in the starter code

The starter code in the brief shows `def init(...)`. The underscores were most likely lost when the brief was formatted. Every constructor **must** be named `__init__`. With `init`, Python never calls the method: `title` and the other attributes are never set, and `total_items` never goes up.

---

## Phase 0: Project setup

- [ ] Create the `library_manager/` folder.
- [ ] Add `models.py` and `main.py` with the starter code, renaming `init` to `__init__` everywhere.
- [ ] Check that `python3 --version` reports 3.12 or later.

**Checkpoint:** `python3 main.py` runs without errors. Some features will still be missing because of the TODOs.

---

## Phase 1: Abstract parent `LibraryItem`

- [ ] Inherit from `ABC`.
- [ ] Class attribute `total_items = 0`, increased via `LibraryItem.total_items += 1` in `__init__`.
- [ ] `__init__(self, title, item_id)` stores `title`, `item_id` and a private `self.__available = True`.
- [ ] `is_available()` returns `self.__available`.
- [ ] `mark_borrowed()` sets `self.__available = False`.
- [ ] `mark_returned()` sets `self.__available = True`.
- [ ] Declare `late_fee(self, days_late)` with `@abstractmethod`.

**Checkpoint:** `LibraryItem("x", 1)` raises `TypeError` (you can't instantiate an abstract class).

---

## Phase 2: Child classes

| Class      | Extra field        | `DAILY_RATE` | `late_fee(3)` |
|------------|--------------------|--------------|---------------|
| `Book`     | `author`           | 2            | Rs 6          |
| `Magazine` | `issue_number`     | 1            | Rs 3          |
| `DVD`      | `duration_minutes` | 5            | Rs 15         |

For each class:
- [ ] Call `super().__init__(title, item_id)`, then store the extra field.
- [ ] Implement `late_fee(days_late)` as `days_late * self.DAILY_RATE`.
- [ ] Implement `describe()`, which returns one line, for example:
  - `Book: Python 101 by A. Rao (ID 1)`
  - `Magazine: Tech Monthly, issue 42 (ID 2)`
  - `DVD: Inception, 148 min (ID 3)`

**Checkpoint:** `print(Book("Python 101", 1, "A. Rao").describe())` prints a readable line, and `LibraryItem.total_items` goes up with each new object.

---

## Phase 3: `Member` class

- [ ] `__init__(self, name, member_id, max_items=3)` with a private `self.__borrowed = []`.
- [ ] `borrow(item)`:
  1. If `not item.is_available()`, raise `ValueError(f"'{item.title}' is already borrowed.")`
  2. If `len(self.__borrowed) >= self.max_items`, raise `ValueError(f"{self.name} has reached the limit of {self.max_items} items.")`
  3. Otherwise call `item.mark_borrowed()` and append the item to `__borrowed`.
- [ ] `return_item(item, days_late=0)`:
  1. If the item is not in `__borrowed`, raise `ValueError(f"{self.name} has not borrowed '{item.title}'.")`
  2. Otherwise call `item.mark_returned()`, remove the item from the list and `return item.late_fee(days_late)`.
- [ ] `borrowed_titles()` returns a **new** list of titles and never the private list itself.

**Design note:** check availability *before* the limit, and change nothing until every check has passed. A failed `borrow` then leaves the item and the member exactly as they were.

**Checkpoint:** borrowing a 4th item, or the same item twice, raises `ValueError` with the right message.

---

## Phase 4: Demo in `main.py` (polymorphism and error handling)

- [ ] Import `Book, Magazine, DVD, Member`.
- [ ] Create one item of each type and 2 members (`alice` with the default limit, `bob` with `max_items=1`).
- [ ] **Successful borrow:** Alice borrows the book, and the program prints `describe()`.
- [ ] **Error: already borrowed.** Bob tries to borrow the same book.
- [ ] **Error: limit reached.** Bob borrows the magazine, then tries to borrow the DVD.
- [ ] **Error: not borrowed.** Someone tries to return an item they don't hold.
- [ ] **Successful return with a fee:** Alice returns the book 3 days late, and the program prints the fee.
- [ ] Print `borrowed_titles()` for each member before and after.
- [ ] **Polymorphism:** loop over `[book, magazine, dvd]` and print `describe()` and `late_fee(3)`, with **no** `if`/`isinstance` on the type.
- [ ] Wrap every risky call in its own `try / except ValueError as e:` and print a friendly message, so that one failure doesn't skip the steps after it.
- [ ] Print `LibraryItem.total_items`.

**Checkpoint:** the output shows fees of **Rs 6, Rs 3 and Rs 15** for 3 days late, and every error case prints a message without a traceback.

---

## Phase 5: Encapsulation proof

- [ ] In `main.py`, try `book.__available` inside `try / except AttributeError` and print what happens.
- [ ] Then print `book.is_available()` to show the correct way to read it.
- [ ] Optional: print `book._LibraryItem__available` to show that name mangling is a convention and not real security. Explain this in the README rather than relying on it.

---

## Phase 6: Reflection (`README.md`)

Answer each question in 2–3 sentences:

1. **Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?**
   Hint: an abstract class is a contract that every child must implement. Creating `DVD(...)` without `late_fee()` raises `TypeError` at the moment the object is created.
2. **What happens when you read `item.__available` from outside the class, and why use `is_available()`?**
   Hint: name mangling renames the attribute to `_LibraryItem__available`, so the read raises `AttributeError`. A method gives controlled, read-only access.
3. **What is the difference between `LibraryItem.total_items` and `self.title`?**
   Hint: there is one class attribute shared by all objects, while every object has its own instance attribute.

Also add a short "How to run" section: `python3 main.py`.

---

## Phase 7: Final run and submission

- [ ] Run `python3 main.py > output.txt` and check that the file holds the full output.
- [ ] Check that no external packages are imported (only `abc`).
- [ ] Remove all `TODO` comments and `pass` placeholders.
- [ ] Run a final check on Python 3.12+.
- [ ] Submit the folder or push it to a GitHub repository.

---

## Final test checklist

| # | Test | Expected result |
|---|------|-----------------|
| 1 | `LibraryItem("x", 1)` | `TypeError` |
| 2 | Create 3 items | `LibraryItem.total_items == 3` |
| 3 | `late_fee(3)` for Book, Magazine, DVD | 6, 3, 15 |
| 4 | Borrow an item that is already borrowed | `ValueError`, "already borrowed" |
| 5 | Borrow beyond `max_items` | `ValueError`, "limit" |
| 6 | Return an item that isn't borrowed | `ValueError`, "not borrowed" |
| 7 | Return 3 days late | Returns the correct fee, and the item is available again |
| 8 | `item.__available` from outside | `AttributeError` |
| 9 | `borrowed_titles()` | List of titles; changing it doesn't change the member |
| 10 | Full `main.py` run | No tracebacks; readable output |
