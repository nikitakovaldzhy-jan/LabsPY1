import math
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

# TODO Рассчитайте подушку безопасности, чтобы протянуть 10 месяцев без долгов

money_capital = 0  # пока подушки нет — будем её накапливать
current_spend = spend  # расходы текущего месяца

for _ in range(months):
    # расходы сначала покрываются зарплатой
    shortage = current_spend - salary

    # нехватку покрывает подушка безопасности
    if shortage > 0:
        money_capital += shortage

    # со следующего месяца расходы растут на 3%
    current_spend *= (1 + increase)

money_capital = round(money_capital)  # округляем до целого в большую сторону

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", money_capital)