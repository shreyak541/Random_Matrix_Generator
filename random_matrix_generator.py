import random

print("                   Random Matrix Generator                  ")
print("------------------------------------------------------------")

rows = int(input("\nEnter number of rows: "))
cols = int(input("Enter number of columns: "))
low = int(input("Enter minimum random value: "))
high = int(input("Enter maximum random value: "))

matrix = []
for _ in range(rows):
    row = []
    for _ in range(cols):
        row.append(random.randint(low, high))
    matrix.append(row)

print("\nGenerated Matrix:")
for row in matrix:
    print(row)

