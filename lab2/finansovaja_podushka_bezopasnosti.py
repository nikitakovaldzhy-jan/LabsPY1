money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен

# TODO Посчитайте количество  месяцев, которое можно протянуть без долгов

month = 0
current_spend = spend  # расходы текущего месяца

while True:
    budget = money_capital + salary  # бюджет текущего месяца

    if current_spend > budget:
        break  # траты превышают бюджет — долг

    # Месяц прожит без долгов
    money_capital = budget - current_spend
    month += 1

    # Со следующего месяца расходы растут на 5%
    current_spend *= (1 + increase)

print("Количество месяцев, которое можно протянуть без долгов:", month)