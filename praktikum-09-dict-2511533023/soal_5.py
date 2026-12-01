n = int(input("Masukkan angka: "))
cash_records = {}


for _ in range(n):
    data = input().split()
    name = data[0]
    amount = int(data[1])
    
    if name in cash_records:
        cash_records[name] += amount
    else:
        cash_records[name] = amount

total_cash = 0
top_contributor = ""
highest_amount = 0


for name, total in cash_records.items():
    print(f"{name}: {total}")
    total_cash += total
    
    
    if total > highest_amount:
        highest_amount = total
        top_contributor = name

print(f"Total cash: {total_cash}")
print(f"Top contributor: {top_contributor} ({highest_amount})")