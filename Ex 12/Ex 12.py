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
}]
}

with open("Магазин.json", 'w', encoding="utf-8") as file:
    json.dump(shop, file, ensure_ascii=False, indent=2)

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