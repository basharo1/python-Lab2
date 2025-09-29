import csv


with open("books-en.csv", "r", encoding="latin-1") as f:
    reader = csv.reader(f, delimiter=";")
    next(reader)  

    count = 0
    for row in reader:
        if len(row) < 2:
            continue
        title = row[1]  
        if len(title) > 30:
            count += 1

print("Number of Book with title > 30 =", count)