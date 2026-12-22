import sqlite3
import logging

logging.basicConfig(
    filename="security_alerts.log",
    level=logging.WARNING,
    format="%(asctime)s - %(message)s",
    encoding="utf-8"
)

db = sqlite3.connect("shop.db")

db.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price REAL
)
""")

products = [
    (1, "RTX 4060", 13500),
    (2, "Intel Core i5", 8500),
    (3, "Kingston SSD", 2300),
    (4, "Logitech Mouse", 1200),
    (5, "Samsung Monitor", 7500)
]

db.executemany(
    "INSERT OR IGNORE INTO products VALUES (?, ?, ?)",
    products
)
db.commit()


def show_products(rows):
    if not rows:
        print("Товарів не знайдено.")
        return

    for product in rows:
        print(f"{product[0]}. {product[1]} - {product[2]:.2f} грн")


def search_product():
    name = input("Введіть назву товару: ")

    if any(symbol in name for symbol in ("'", ";", "--")):
        logging.warning("Нетипове введення: %r", name)
        print("Нетипове введення записано до журналу.")

    rows = db.execute(
        "SELECT * FROM products WHERE name = ?",
        (name,)
    ).fetchall()

    show_products(rows)


while True:
    print("\n=== Інтернет-магазин комп'ютерної техніки ===")
    print("1. Переглянути товари")
    print("2. Пошук товару")
    print("0. Вихід")

    choice = input("Оберіть дію: ")

    if choice == "1":
        show_products(db.execute("SELECT * FROM products").fetchall())

    elif choice == "2":
        search_product()

    elif choice == "0":
        break

    else:
        print("Некоректний вибір.")

db.close()