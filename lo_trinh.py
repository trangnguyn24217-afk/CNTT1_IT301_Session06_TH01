SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    return SAMPLE[:]


def check_name(name):
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def _check_pos(pos, max_pos):
    if type(pos) is not int or not 1 <= pos <= max_pos:
        raise ValueError(f"Vị trí phải từ 1 đến {max_pos}")


def insert_stop(route, pos, name):
    n = len(route)
    _check_pos(pos, n + 1)
    name = check_name(name)
    route.append(None)
    shifts = 0
    i = n
    while i > pos - 1:
        route[i] = route[i - 1]
        shifts += 1
        i -= 1
    route[pos - 1] = name
    return shifts


def remove_stop(route, pos):
    n = len(route)
    _check_pos(pos, n)
    removed = route[pos - 1]
    shifts = 0
    for i in range(pos - 1, n - 1):
        route[i] = route[i + 1]
        shifts += 1
    route.pop()
    return removed, shifts


def reverse_range(route, i, j):
    swaps = 0
    while i < j:
        route[i], route[j] = route[j], route[i]
        swaps += 1
        i += 1
        j -= 1
    return swaps


def reverse_route(route):
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    n = len(route)
    _check_pos(k, n)
    swaps = reverse_range(route, 0, k - 2)
    swaps += reverse_range(route, k - 1, n - 1)
    swaps += reverse_range(route, 0, n - 1)
    return swaps