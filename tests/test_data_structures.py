"""Tests for data_structures module."""

import pytest

from repo_g4ke2eel.data_structures import (
    Queue,
    Stack,
    chunk,
    deep_merge,
    flatten,
    group_by,
    invert_dict,
    unique,
)


# --- Stack ---

class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push("a")
        assert s.peek() == "a"
        assert s.size() == 1

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty()
        s.push(1)
        assert not s.is_empty()

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push(1)
        s.push(2)
        assert s.size() == 2

    def test_clear(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.clear()
        assert s.is_empty()
        assert s.size() == 0

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="Pop from empty stack"):
            s.pop()

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="Peek at empty stack"):
            s.peek()


# --- Queue ---

class TestQueue:
    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.dequeue() == "a"
        assert q.dequeue() == "b"

    def test_front(self):
        q = Queue()
        q.enqueue(10)
        assert q.front() == 10
        assert q.size() == 1

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty()
        q.enqueue(1)
        assert not q.is_empty()

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue(1)
        q.enqueue(2)
        assert q.size() == 2

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.clear()
        assert q.is_empty()

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="Dequeue from empty queue"):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="Front of empty queue"):
            q.front()


# --- flatten ---

class TestFlatten:
    def test_flat_list(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested(self):
        assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]

    def test_empty(self):
        assert flatten([]) == []

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]]]) == [1, 2]

    def test_non_list_raises(self):
        with pytest.raises(TypeError, match="Expected list"):
            flatten("not a list")


# --- chunk ---

class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_single_element_chunks(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_chunk_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_invalid_size_raises(self):
        with pytest.raises(ValueError, match="Chunk size must be positive"):
            chunk([1], 0)

    def test_non_list_raises(self):
        with pytest.raises(TypeError, match="Expected list"):
            chunk("not a list", 2)

    def test_non_int_size_raises(self):
        with pytest.raises(TypeError, match="Expected int for size"):
            chunk([1, 2], 2.5)


# --- unique ---

class TestUnique:
    def test_with_duplicates(self):
        assert unique([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert unique([]) == []

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_with_dicts(self):
        items = [{"a": 1}, {"b": 2}, {"a": 1}]
        result = unique(items)
        assert len(result) == 2

    def test_non_list_raises(self):
        with pytest.raises(TypeError, match="Expected list"):
            unique("not a list")

    def test_unhashable_item_raises(self):
        with pytest.raises(TypeError, match="Unhashable item at index 1"):
            unique([1, [2, 3], 4])


# --- deep_merge ---

class TestDeepMerge:
    def test_simple(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_nested(self):
        base = {"a": {"x": 1, "y": 2}}
        override = {"a": {"y": 3, "z": 4}}
        result = deep_merge(base, override)
        assert result == {"a": {"x": 1, "y": 3, "z": 4}}

    def test_override_non_dict(self):
        base = {"a": {"x": 1}}
        override = {"a": "replaced"}
        assert deep_merge(base, override) == {"a": "replaced"}

    def test_non_dict_base_raises(self):
        with pytest.raises(TypeError, match="Expected dict for base"):
            deep_merge("not a dict", {"a": 1})

    def test_non_dict_override_raises(self):
        with pytest.raises(TypeError, match="Expected dict for override"):
            deep_merge({"a": 1}, "not a dict")


# --- invert_dict ---

class TestInvertDict:
    def test_simple(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self):
        assert invert_dict({}) == {}

    def test_duplicate_values_raises(self):
        with pytest.raises(ValueError, match="Duplicate value"):
            invert_dict({"a": 1, "b": 1})

    def test_unhashable_value_raises(self):
        with pytest.raises(TypeError, match="Unhashable value"):
            invert_dict({"a": [1, 2]})

    def test_non_dict_raises(self):
        with pytest.raises(TypeError, match="Expected dict"):
            invert_dict("not a dict")


# --- group_by ---

class TestGroupBy:
    def test_basic(self):
        items = [
            {"type": "fruit", "name": "apple"},
            {"type": "veggie", "name": "carrot"},
            {"type": "fruit", "name": "banana"},
        ]
        result = group_by(items, "type")
        assert len(result["fruit"]) == 2
        assert len(result["veggie"]) == 1

    def test_missing_key_raises(self):
        items = [{"name": "apple"}, {"type": "veggie", "name": "carrot"}]
        with pytest.raises(KeyError, match="Missing grouping key 'type' in item at index 0"):
            group_by(items, "type")

    def test_non_list_raises(self):
        with pytest.raises(TypeError, match="Expected list"):
            group_by("not a list", "key")

    def test_non_dict_item_raises(self):
        with pytest.raises(TypeError, match="Expected dict at index 1"):
            group_by([{"a": 1}, "not a dict"], "a")

    def test_non_str_key_raises(self):
        with pytest.raises(TypeError, match="Expected str for key"):
            group_by([{"a": 1}], 123)
