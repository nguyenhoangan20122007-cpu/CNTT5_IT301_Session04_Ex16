def _count_pascal(n, k, cache):
    state = (n, k)
    if state not in cache:
        if k == 0 or k == n:
            cache[state] = 1
        else:
            take_last = _count_pascal(n - 1, k - 1, cache)
            skip_last = _count_pascal(n - 1, k, cache)
            cache[state] = take_last + skip_last
    return cache[state]


def choose_count_v1(n, k):
    if k < 0 or k > n:
        return 0
    try:
        return _count_pascal(n, k, {})
    except RecursionError:
        return choose_count_v2(n, k)


def choose_count_v2(n, k):
    if k < 0 or k > n:
        return 0
    steps = min(k, n - k)
    ways = 1
    for selected in range(1, steps + 1):
        ways = ways * (n - steps + selected) // selected
    return ways

def prize_message(n, k):
    if type(n) is not int or type(k) is not int or n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    ways = choose_count_v2(n, k)
    return f"Có {ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
