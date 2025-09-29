import csv

books = []

with open("books-en.csv", encoding="latin-1") as f:
    reader = csv.DictReader(f, delimiter=";")
    for row in reader:
        try:
            price = float(row["Price"])
            downloads = int(row["Downloads"])
            if price <= 150:
                books.append({
                    "Title": row["Book-Title"],
                    "Author": row["Book-Author"],
                    "Publisher": row["Publisher"],
                    "Downloads": downloads,
                    "Price": price
                })
        except ValueError:
            continue

publishers = set([b["Publisher"] for b in books])
print("Number of publishers:", len(publishers))
print("Sample publishers:")
for p in list(publishers)[:15]:
    print(p)

top20 = sorted(books, key=lambda x: x["Downloads"], reverse=True)[:20]

print("\nTop 20 books are:")
for b in top20:
    print(f"{b['Title']} ({b['Downloads']} downloads, {b['Price']} RUB)")