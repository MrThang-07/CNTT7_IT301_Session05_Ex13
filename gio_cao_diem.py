"""Tìm khung giờ cao điểm của một quận cho đội tài xế GrabBike."""


def busiest_window_v1(trips, k):
    """Duyệt và tính lại tổng từng khung. Thời gian O((n-k+1)*k), bộ nhớ O(1)."""
    n = len(trips)
    if k <= 0 or k > n:
        return None

    best_start = 0
    best_total = 0
    for i in range(k):
        best_total += trips[i]

    for start in range(1, n - k + 1):
        current_total = 0
        for i in range(start, start + k):
            current_total += trips[i]
        if current_total > best_total:
            best_total = current_total
            best_start = start

    return best_start, best_total


def busiest_window_v2(trips, k):
    """Dùng cửa sổ trượt. Thời gian O(n), bộ nhớ phụ O(1)."""
    n = len(trips)
    if k <= 0 or k > n:
        return None

    current_total = 0
    for i in range(k):
        current_total += trips[i]

    best_total = current_total
    best_start = 0
    for end in range(k, n):
        current_total = current_total - trips[end - k] + trips[end]
        if current_total > best_total:
            best_total = current_total
            best_start = end - k + 1

    return best_start, best_total


def window_message(trips, k):
    """Tạo thông báo bằng cửa sổ trượt. Thời gian O(n), bộ nhớ phụ O(1)."""
    if k <= 0:
        return "Độ dài khung giờ phải lớn hơn 0."

    result = busiest_window_v2(trips, k)
    if result is None:
        return f"Chưa đủ dữ liệu: cần ít nhất {k} giờ."

    start, total = result
    end = start + k - 1
    return f"Cao điểm {k} giờ: từ giờ thứ {start} đến giờ thứ {end}, {total} chuyến."


if __name__ == "__main__":
    day = [12, 8, 5, 4, 6, 20, 45, 60, 38, 25, 30, 41, 50, 33, 28, 31, 47, 66, 58, 40, 27, 22, 18, 15]
    print(window_message(day, 3))
    print(window_message(day, 1))
    print(window_message([5, 9, 9, 5], 2))
    print(window_message(day[:2], 3))
    print(window_message(day, 0))
    year = [(h * 37) % 101 for h in range(24 * 365 * 20)]
    print(window_message(year, 1000))
