import pytest
from src.sorting import bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort

SORT_FUNCTIONS = [bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort]


@pytest.mark.parametrize("sort_fn", SORT_FUNCTIONS)
def test_basic_sort(sort_fn):
    assert sort_fn([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]


@pytest.mark.parametrize("sort_fn", SORT_FUNCTIONS)
def test_already_sorted(sort_fn):
    assert sort_fn([1, 2, 3]) == [1, 2, 3]


@pytest.mark.parametrize("sort_fn", SORT_FUNCTIONS)
def test_reverse_sorted(sort_fn):
    assert sort_fn([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


@pytest.mark.parametrize("sort_fn", SORT_FUNCTIONS)
def test_single_element(sort_fn):
    assert sort_fn([42]) == [42]


@pytest.mark.parametrize("sort_fn", SORT_FUNCTIONS)
def test_empty(sort_fn):
    assert sort_fn([]) == []


@pytest.mark.parametrize("sort_fn", SORT_FUNCTIONS)
def test_original_unchanged(sort_fn):
    original = [3, 1, 2]
    sort_fn(original)
    assert original == [3, 1, 2]
