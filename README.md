# Campus Library Manager

## How to run

```bash
python3 main.py
```

## Reflection

1. `LibraryItem` is abstract because it defines the shared library-item contract while each item type must provide its own `late_fee()` calculation. If `DVD` does not implement `late_fee()`, it remains abstract and creating `DVD(...)` raises `TypeError`.

2. Reading `item.__available` from outside the class raises `AttributeError` because Python name-mangles the attribute to `_LibraryItem__available`. `is_available()` provides the supported, controlled way to read availability.

3. `LibraryItem.total_items` is a class attribute shared by every item object, while `self.title` is an instance attribute with a separate value for each object.
