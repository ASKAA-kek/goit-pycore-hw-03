def final_function(num: int, nth: int) -> int:
    if nth <= 0:
        return -1

    return (abs(num) // (10 ** (nth - 1))) % 10


assert final_function(5673, 4) == 5
assert final_function(129, 2) == 2
assert final_function(-2825, 3) == 8
assert final_function(-456, 4) == 0
assert final_function(0, 20) == 0
assert final_function(65, 0) == -1
assert final_function(24, -8) == -1
assert final_function(42, 5) == 0