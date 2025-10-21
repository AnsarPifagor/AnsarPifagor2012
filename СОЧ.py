products = {
    "яблоко": 50,
    "банан": 30,
    "хлеб": 40,
    "молоко": 60
}

cart = []
history = []

def show_products():
    print("\nТовары:")
    for p, c in products.items():
        print(f"- {p}: {c} руб.")
    history.append("просмотрены товары")

def show_cart():
    if not cart:
        print("\nКорзина пуста.\n")
        return
    print("\nКорзина:")
    s = 0
    for i in cart:
        print(f"- {i}: {products[i]} руб.")
        s = s + products[i]
    print(f"Итого: {s} руб.\n")
    history.append("просмотрена корзина")

def add_to_cart(p):
    if p in products:
        cart.append(p)
        print(f"{p} добавлен.\n")
        history.append(f"добавлен {p}")
    else:
        print("Нет такого товара.\n")

def remove_from_cart(p):
    if p in cart:
        cart.remove(p)
        print(f"{p} удален.\n")
        history.append(f"удален {p}")
    else:
        print("Нет в корзине.\n")

def checkout():
    if not cart:
        print("\nКорзина пуста.\n")
        return
    s = 0
    for i in cart:
        s = s + products[i]
    print(f"\nЗаказ оформлен. Сумма: {s} руб.\n")
    history.append(f"заказ на {s} руб.")
    cart.clear()

def show_help():
    print("""
товары   - список товаров
корзина  - показать корзину
добавить - добавить товар
удалить  - удалить товар
заказать - оформить заказ
помощь   - команды
выход    - выход
""")

def main():
    print("Добро пожаловать в магазин!")
    name = input("Введите имя: ")
    print(f"Здравствуйте, {name}!\n")
    show_help()

    while True:
        cmd = input("Команда: ").lower()
        if cmd == "товары":
            show_products()
        elif cmd == "корзина":
            show_cart()
        elif cmd == "добавить":
            add_to_cart(input("Товар: ").lower())
        elif cmd == "удалить":
            remove_from_cart(input("Товар: ").lower())
        elif cmd == "заказать":
            checkout()
        elif cmd == "помощь":
            show_help()
        elif cmd == "выход":
            print(f"\nПока, {name}!")
            print("История:")
            for h in history:
                print("-", h)
            break
        else:
            print("Неизвестная команда.\n")

main()