"""Tìm kỳ nghỉ liên tiếp rẻ nhất bằng kỹ thuật cửa sổ trượt."""

import sys


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def _validate_nights(k):
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")


def window_totals(nightly, k):
    """Trả tổng giá của mọi cửa sổ liên tiếp có k đêm."""
    _validate_nights(k)
    if k > len(nightly):
        return []

    total = sum(nightly[:k])
    totals = [total]
    for index in range(k, len(nightly)):
        # Cửa sổ sang phải: thêm đêm mới và bỏ đêm cũ ở đầu cửa sổ.
        total += nightly[index] - nightly[index - k]
        totals.append(total)
    return totals


def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) rẻ nhất hoặc None."""
    totals = window_totals(nightly, k)
    if not totals:
        return None

    best_day = 0
    best_total = totals[0]
    for day, total in enumerate(totals[1:], start=1):
        # Chỉ thay khi rẻ hơn; bằng giá thì giữ ngày sớm nhất.
        if total < best_total:
            best_day = day
            best_total = total
    return best_day, best_total


def stays_within(nightly, k, budget):
    """Trả các ngày nhận phòng có tổng giá không vượt ngân sách."""
    totals = window_totals(nightly, k)
    return [day for day, total in enumerate(totals) if total <= budget]


def stay_report(nightly, k, budget):
    """Tạo hai dòng báo cáo kỳ nghỉ rẻ nhất và các kỳ vừa ngân sách."""
    _validate_nights(k)
    if k > len(nightly):
        return [f"{k} đêm: bảng giá chỉ có {len(nightly)} đêm"]

    cheapest = cheapest_stay(nightly, k)
    within = stays_within(nightly, k, budget)
    best_day, best_total = cheapest
    lines = [f"{k} đêm rẻ nhất: nhận ngày {best_day}, tổng {best_total}"]
    if within:
        days = ", ".join(str(day) for day in within)
    else:
        days = "không có ngày nào"
    lines.append(f"Vừa ngân sách {budget}: nhận ngày {days}")
    return lines


if __name__ == "__main__":
    nightly = [1000, 1000, 1000, 1000, 1100, 700, 800, 800, 800, 900, 1000, 1000, 1000, 1050]
    for line in stay_report(nightly, 3, 2500):
        print(line)
    for line in stay_report(nightly, 3, 2000):
        print(line)
    for line in stay_report(nightly, 14, 14000):
        print(line)
    for line in stay_report(nightly, 15, 14000):
        print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print(f"Lỗi: {error}")
