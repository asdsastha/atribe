

from abc import ABC, abstractmethod

class LibraryItem(ABC):

    total_items = 0

    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id
        LibraryItem.total_items += 1
        self.__available = True
        
    def is_available(self):
        return self.__available

    def mark_borrowed(self):
        self.__available = False

    def mark_returned(self):
        self.__available = True

    @abstractmethod
    def late_fee(self, days_late: int):  #now every item that is derived from LibraryItem must implement this method
        ...


class Book(LibraryItem):
    DAILY_RATE = 2

    def __init__(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author

    def late_fee(self, days_late: int):
        return days_late * self.DAILY_RATE

    def describe(self):
        return f"Book: {self.title} by {self.author} (ID {self.item_id})"

class DVD(LibraryItem):
    DAILY_RATE = 5

    def __init__(self, title, item_id, duration_minutes):
        super().__init__(title, item_id)
        self.duration_minutes = duration_minutes

    def late_fee(self, days_late: int):
        return days_late * self.DAILY_RATE

    def describe(self):
        return f"DVD: {self.title}, {self.duration_minutes} min (ID {self.item_id})"

class Magazine(LibraryItem):
    DAILY_RATE = 1

    def __init__(self, title, item_id, issue_number):
        super().__init__(title, item_id)
        self.issue_number = issue_number

    def late_fee(self, days_late: int):
        return days_late * self.DAILY_RATE

    def describe(self):
        return f"Magazine: {self.title}, issue {self.issue_number} (ID {self.item_id})"


class Member:
    total_members = 0

    def __init__(self, name, member_id, max_items=3):
        self.name = name
        self.member_id = member_id
        self.max_items = max_items
        self.__borrowed = []
        Member.total_members += 1

    def borrow(self, item):
        if not isinstance(item, LibraryItem):
            raise TypeError("Only LibraryItem instances can be borrowed.")
        if not item.is_available():
            raise ValueError(f"'{item.title}' is already borrowed.")
        if len(self.__borrowed) >= self.max_items:
            raise ValueError(
                f"{self.name} has reached the limit of {self.max_items} items."
            )

        item.mark_borrowed()
        self.__borrowed.append(item)

    def borrowed_titles(self):
        return [item.title for item in self.__borrowed]

    def return_item(self, item, days_late: int = 0):
        if not isinstance(item, LibraryItem):
            raise TypeError("Only LibraryItem instances can be returned.")
        if item not in self.__borrowed:
            raise ValueError(f"{self.name} has not borrowed '{item.title}'.")

        item.mark_returned()
        self.__borrowed.remove(item)
        return item.late_fee(days_late)