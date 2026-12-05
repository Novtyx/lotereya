import json
import random
from pathlib import Path

ticket_price = 1

DEFAULT_TIRAGE = {7: 100, 15: 500, 42: 50, 50: 1000}

tips = [
    "Совет: тратьте больше денег на билеты - один из них точно выигрышный",
    "Совет: лудомания - пугалка социалистов",
    "Совет: баланс бесконечен",
]


def show_help():
    print("""
help - помощь по командам
buy {количество} - купить билеты
draw {номер билета} - проверить билет

tip - случайная подсказка
report - показать баланс и билеты
stats - статистика по генератору
exit - выход
""")


def random_tip():
    return random.choice(tips)


def buy(tickets, qty):
    start = len(tickets) + 1
    tickets.extend(range(start, start + qty))
    return tickets


def draw(tickets, tirage, number):
    if number in tickets and number in tirage:
        return True
    return False


def add_win(wins_set, n):
    wins_set.add(n)
    return wins_set


def even_tickets(tickets):
    return [t for t in tickets if t % 2 == 0]


def plus_one(tickets):
    return [t + 1 for t in tickets]


def ticket_statuses(tickets, tirage):
    return ["выигрышный" if t in tirage else "проигрышный" for t in tickets]


def gen_winning_tickets(tickets, tirage):
    return (t for t in tickets if t in tirage)


def gen_losing_tickets(tickets, tirage):
    return (t for t in tickets if t not in tirage)


def gen_numbers(tickets):
    return (t for t in tickets)


def get_stats(tickets, tirage):
    total = 0
    wins = 0
    loses = 0
    prize_total = 0

    for ticket in gen_numbers(tickets):
        total += 1
        if ticket in tirage:
            wins += 1
            prize_total += tirage[ticket]
        else:
            loses += 1

    return {
        "total": total,
        "wins": wins,
        "loses": loses,
        "prize_total": prize_total,
    }


def load_lottery(path="lottery.json"):
    p = Path(path)

    if not p.exists():
        return {"tickets": [], "tirage": dict(DEFAULT_TIRAGE)}

    text = p.read_text(encoding="utf-8")
    data = json.loads(text)

    raw_tirage = data.get("tirage", {})
    tirage = {int(k): v for k, v in raw_tirage.items()}

    return {
        "tickets": list(data.get("tickets", [])),
        "tirage": tirage,
    }


def save_lottery(data, path="lottery.json"):
    out = {
        "tickets": list(data.get("tickets", [])),
        "tirage": {str(k): v for k, v in data.get("tirage", {}).items()},
    }
    Path(path).write_text(
        json.dumps(out, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )