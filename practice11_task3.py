import csv
with open("products.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    print("Нужно купить:")
    sum = 0
    for row in reader:
        name = row["продукт"]
        quant = int(row["количество"])
        price = int(row["цена"])
        cost = quant * price
        sum += cost
        print(f"{name} - {quant} шт. за {price} руб.")

print("итоговая сумма: ",sum," руб.")