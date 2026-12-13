from datetime import datetime

def get_days_from_today(date_str) -> int:

    if not isinstance(date_str, str):
        raise ValueError("Дата повинна бути передана рядком у форматі 'РРРР-ММ-ДД'.")

    try:
        target_date = datetime.strptime(date_str.strip(), "%Y-%m-%d").date()
    except ValueError as exc:
        raise ValueError(
            f"Неправильний формат дати: '{date_str}'. Очікується формат 'РРРР-ММ-ДД'."
        ) from exc

    today_date = datetime.today().date()
    return (today_date - target_date).days


print(get_days_from_today("2020-10-09"))



import random

def get_ticket_numbers(min_num: int, max_num: int, quantity: int) -> list[int]:
    if not all(
        isinstance(val, int) and not isinstance(val, bool)
        for val in (min_num, max_num, quantity)
    ):
        return []

    available_count = max_num - min_num + 1

    if (
        min_num < 1
        or max_num > 1000
        or min_num > max_num
        or quantity <= 0
        or quantity > available_count
    ):
        return []

    selected_numbers = random.sample(range(min_num, max_num + 1), k=quantity)
    return sorted(selected_numbers)


lottery_numbers = get_ticket_numbers(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)