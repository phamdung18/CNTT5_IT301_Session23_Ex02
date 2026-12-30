import pytest

from ky_nghi_re_nhat import cheapest_stay, stay_report, stays_within, window_totals


def test_window_totals_slides_correctly():
    assert window_totals([2, 4, 6, 8, 10], 3) == [12, 18, 24]


def test_cheapest_tie_keeps_earliest_day():
    assert cheapest_stay([5, 1, 4, 1, 5], 2) == (1, 5)


def test_budget_is_inclusive_and_days_are_ascending():
    assert stays_within([100, 100, 100, 100], 2, 200) == [0, 1, 2]


def test_k_larger_than_table_and_empty_table():
    assert window_totals([1, 2], 3) == []
    assert cheapest_stay([1, 2], 3) is None
    assert stays_within([], 1, 10) == []
    assert stay_report([1, 2], 3, 10) == ["3 đêm: bảng giá chỉ có 2 đêm"]


def test_invalid_k_raises_value_error():
    for function in (window_totals, cheapest_stay, stays_within, stay_report):
        with pytest.raises(ValueError, match="số đêm phải lớn hơn 0"):
            function([1, 2], 0, 10) if function in (stays_within, stay_report) else function([1, 2], 0)


def test_large_input_uses_linear_sliding_window():
    nightly = [1] * 365_000
    result = cheapest_stay(nightly, 90_000)
    assert result == (0, 90_000)
