import csv

filename = "books-en.csv"
author_search = input("Enter author name: ")

results = []

with open(filename, encoding='latin-1') as csvfile:  
    reader = csv.reader(csvfile, delimiter=';')
    header = next(reader)
    for row in reader:
        if author_search.lower() in row[2].lower():
            results.append(row[1])

print(f"\nBooks by '{author_search}':")
for i, title in enumerate(results, 1):
    print(f"{i}. {title}")