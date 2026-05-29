import json

shop = {"products": [
{
    "name": "Шоколад",
    "price": 50,
    "available": True,
    "weight": 100
},
{
    "name": "Кофе",
    "price": 100,
    "available": False,
    "weight": 250
},
{
    "name": "Чай",
    "price": 70,
    "available": True,
    "weight": 50
}
]}

with open("Магазин.json", 'w', encoding="utf-8") as file:
    json.dump(shop, file, ensure_ascii=False, indent=2)

print("Добавление новых товаров в магазин")

count = int(input("Сколько товаров хотите добавить? "))

with open("Магазин.json", 'r', encoding="utf-8") as file:
    data = json.load(file)

for i in range(count):
    print(f"Товар {i + 1}:")

    name = input("Название товара: ")
    price = int(input("Цена: "))
    weight = int(input("Вес: "))

    available_input = input("Есть в наличии? (да/нет): ").lower()
    if available_input == "да" or available_input == "yes":
        available = True
    else:
        available = False

    new_product = {
        "name": name,
        "price": price,
        "available": available,
        "weight": weight
    }

    data["products"].append(new_product)
    print(f"Товар {name} добавлен!")

with open("Магазин.json", 'w', encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=2)

print()
print("ИТОГОВЫЙ СПИСОК ТОВАРОВ В МАГАЗИНЕ:")

with open("Магазин.json", 'r', encoding="utf-8") as file:
    data = json.load(file)

    for product in data["products"]:
        print(f"Название: {product['name']}")
        print(f"Цена: {product['price']}")
        print(f"Вес: {product['weight']}")

        if product["available"]:
            print("В наличии")
        else:
            print("Нет в наличии!")
        print()