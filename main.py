import lotereya_data as ld

data = ld.load_lottery()
tickets = data["tickets"]
tirage = data["tirage"]

balance = 100
wins_set = set()

print("Вы принимаете участие в лотерее. Купим билетики?")
ld.show_help()

while True:
    cmd = input("> ").strip().lower()

    if cmd == "help":
        ld.show_help()

    elif cmd.startswith("buy"):
        parts = cmd.split()
        if len(parts) == 2 and parts[1].isdigit() and 1 <= int(parts[1]) <= 1000:
            qty = int(parts[1])
            cost = qty * ld.ticket_price
            if cost > balance:
                print(f"Недостаточно средств. Нужно {cost}, у вас {balance}")
                continue
            balance -= cost
            ld.buy(tickets, qty)
            ld.save_lottery({"tickets": tickets, "tirage": tirage})
            print(f"Куплено {qty} билетов. Баланс: {balance}")
        else:
            print("Введите корректное значение количества билетов")

    elif cmd.startswith("draw"):
        parts = cmd.split()
        if len(parts) == 2 and parts[1].isdigit():
            number = int(parts[1])
            if number not in tickets:
                print("У вас нет такого билета")
                continue
            if ld.draw(tickets, tirage, number):
                ld.add_win(wins_set, number)
                balance += tirage[number]
                print(f"Да! Билет {number} выигрышный. Приз: {tirage[number]}")
                print(f"Баланс после выигрыша: {balance}")
        else:
            print("Введите корректный номер билета")

    elif cmd == "tip":
        print(ld.random_tip())

    elif cmd == "report":
        print(f"Баланс: {balance}")
        print(f"Билеты: {tickets}")
        print(f"Выигрышные билеты: {list(ld.gen_winning_tickets(tickets, tirage))}")
        print(f"Проигрышные билеты: {list(ld.gen_losing_tickets(tickets, tirage))}")
        print(f"Чётные билеты: {ld.even_tickets(tickets)}")
        print(f"Билеты+1: {ld.plus_one(tickets)}")
        print(f"Статусы билетов: {ld.ticket_statuses(tickets, tirage)}")

    elif cmd == "stats":
        stats = ld.get_stats(tickets, tirage)
        print(f"Всего билетов: {stats['total']}")
        print(f"Выигрышных: {stats['wins']}")
        print(f"Проигрышных: {stats['loses']}")
        print(f"Суммарный приз: {stats['prize_total']}")

    elif cmd == "exit":
        ld.save_lottery({"tickets": tickets, "tirage": tirage})
        break

    else:
        print("Неизвестная команда")

print("До встречи!")