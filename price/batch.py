import csv
from price import break_even

with open("../products.csv",encoding='utf-8') as f:
    for row in csv.DictReader(f):
        p= break_even(
            float(row["cost"]),
            float(row["shipping"]),
            float(row["commission_rate"]),
            float(row["return_rate"]),
            float(row["return_loss"]),
        )
        print(f'{row["name"]}   保本价: {p:.2f}')