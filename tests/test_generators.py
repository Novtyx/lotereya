import pytest
import lotereya_data as ld


@pytest.mark.parametrize("tickets, tirage, expected", [
    ([1, 2, 3, 7], {7: 100}, [7]),
    ([7, 15, 42], {7: 100, 15: 500, 42: 50}, [7, 15, 42]),
    ([1, 2, 3], {7: 100}, []),
    ([], {7: 100}, []),
])
def test_winning_tickets(tickets, tirage, expected):
    assert list(ld.gen_winning_tickets(tickets, tirage)) == expected


@pytest.mark.parametrize("tickets, tirage, expected", [
    ([1, 2, 3, 7], {7: 100}, [1, 2, 3]),
    ([1, 2, 3], {7: 100}, [1, 2, 3]),
    ([7, 15], {7: 100, 15: 500}, []),
    ([], {7: 100}, []),
])
def test_losing_tickets(tickets, tirage, expected):
    assert list(ld.gen_losing_tickets(tickets, tirage)) == expected


@pytest.mark.parametrize("tickets, expected", [
    ([1, 2, 3], [1, 2, 3]),
    ([], []),
    ([7], [7]),
    ([5, 10, 15], [5, 10, 15]),
])
def test_numbers_generator(tickets, expected):
    assert list(ld.gen_numbers(tickets)) == expected


@pytest.mark.parametrize("tickets, tirage, expected", [
    ([1, 2, 3, 7], {7: 100},
     {"total": 4, "wins": 1, "loses": 3, "prize_total": 100}),
    ([], {}, {"total": 0, "wins": 0, "loses": 0, "prize_total": 0}),
    ([7, 15, 42], {7: 100, 15: 500, 42: 50},
     {"total": 3, "wins": 3, "loses": 0, "prize_total": 650}),
    ([1, 2, 3], {7: 100},
     {"total": 3, "wins": 0, "loses": 3, "prize_total": 0}),
])
def test_stats(tickets, tirage, expected):
    assert ld.get_stats(tickets, tirage) == expected


@pytest.mark.parametrize("tickets, tirage, expected", [
    ([1, 7], {7: 100}, ["проигрышный", "выигрышный"]),
    ([7, 15], {7: 100, 15: 500}, ["выигрышный", "выигрышный"]),
    ([1, 2], {7: 100}, ["проигрышный", "проигрышный"]),
    ([], {7: 100}, []),
])
def test_ticket_statuses(tickets, tirage, expected):
    assert ld.ticket_statuses(tickets, tirage) == expected