"""Data structure utilities: Stack, Queue, and helper functions."""

from typing import Any, Dict, List, Optional


class Stack:
    """A simple stack implementation."""

    def __init__(self) -> None:
        self._items: List[Any] = []

    def push(self, item: Any) -> None:
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self) -> Any:
        """Pop and return the top item from the stack."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Return True if the stack is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the stack."""
        self._items.clear()


class Queue:
    """A simple queue implementation."""

    def __init__(self) -> None:
        self._items: List[Any] = []

    def enqueue(self, item: Any) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self) -> Any:
        """Remove and return the front item from the queue."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self) -> Any:
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Return True if the queue is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the queue."""
        self._items.clear()


def flatten(nested: list) -> list:
    """Flatten a nested list into a single-level list."""
    if not isinstance(nested, list):
        raise TypeError(f"Expected list, got {type(nested).__name__}")
    result: list = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst: list, size: int) -> List[list]:
    """Split a list into chunks of the given size."""
    if not isinstance(lst, list):
        raise TypeError(f"Expected list, got {type(lst).__name__}")
    if not isinstance(size, int):
        raise TypeError(f"Expected int for size, got {type(size).__name__}")
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique(lst: list) -> list:
    """Return a list with duplicates removed, preserving order."""
    if not isinstance(lst, list):
        raise TypeError(f"Expected list, got {type(lst).__name__}")
    seen: set = set()
    result: list = []
    for i, item in enumerate(lst):
        try:
            key: Any = item
            if isinstance(item, dict):
                key = tuple(sorted(item.items()))
            if key not in seen:
                seen.add(key)
                result.append(item)
        except TypeError as exc:
            raise TypeError(
                f"Unhashable item at index {i}: {type(item).__name__}"
            ) from exc
    return result


def deep_merge(base: Dict, override: Dict) -> Dict:
    """Deep-merge two dictionaries, with override taking precedence."""
    if not isinstance(base, dict):
        raise TypeError(f"Expected dict for base, got {type(base).__name__}")
    if not isinstance(override, dict):
        raise TypeError(f"Expected dict for override, got {type(override).__name__}")
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def invert_dict(d: Dict) -> Dict:
    """Invert a dictionary, swapping keys and values.

    Raises ValueError if duplicate values would cause silent key loss.
    """
    if not isinstance(d, dict):
        raise TypeError(f"Expected dict, got {type(d).__name__}")
    inverted: Dict = {}
    for key, value in d.items():
        try:
            hash(value)
        except TypeError as exc:
            raise TypeError(
                f"Unhashable value for key {key!r}: {type(value).__name__}"
            ) from exc
        if value in inverted:
            raise ValueError(
                f"Duplicate value {value!r} for keys {inverted[value]!r} and {key!r}"
            )
        inverted[value] = key
    return inverted


def group_by(items: List[Dict], key: str) -> Dict[str, List[Dict]]:
    """Group a list of dictionaries by a given key.

    Raises KeyError if any item is missing the grouping key.
    """
    if not isinstance(items, list):
        raise TypeError(f"Expected list, got {type(items).__name__}")
    if not isinstance(key, str):
        raise TypeError(f"Expected str for key, got {type(key).__name__}")
    groups: Dict[str, List[Dict]] = {}
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            raise TypeError(f"Expected dict at index {i}, got {type(item).__name__}")
        if key not in item:
            raise KeyError(
                f"Missing grouping key {key!r} in item at index {i}"
            )
        group_key = str(item[key])
        if group_key not in groups:
            groups[group_key] = []
        groups[group_key].append(item)
    return groups
