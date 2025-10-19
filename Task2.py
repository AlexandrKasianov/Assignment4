deposit_account = {
"client_id": "C1025",
"balance": 5000.0,
"currency": "UAH",
"interest_rate": 0.08, # 8% річних
"is_active": True
}
# Обчисліть суму нарахованих відсотків за рік (сума = баланс * відсоткова_ставка)
summ = deposit_account["balance"]*deposit_account["interest_rate"]
#Оновіть значення ключа "balance", додавши до нього нараховані відсотки.
deposit_account["balance"] = summ+deposit_account["balance"]
#Додайте до словника новий ключ "last_update_type" зі значенням "interest accrual"
deposit_account["last_update_type:"] = "interest accrual"
#Змініть значення ключа "is_active" на False, ніби клієнт закрив рахунок
deposit_account["is_active"] = "False"
#Виведіть на екран фінальний оновлений словник
for key in deposit_account:
    print(key, ":" , deposit_account[key])