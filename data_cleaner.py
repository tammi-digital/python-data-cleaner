import csv

cleaned_rows = []

with open("customers.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        if row:
            name = row[0].title()
            email = row[1].lower()
            cleaned_rows.append([name, email])

with open("clean_customers.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(cleaned_rows)

print("Data cleaned successfully!")
