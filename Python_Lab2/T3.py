import random

input_file = "books-en.csv"
output_file = "bibliography-references.txt"

with open(input_file, encoding='latin-1') as f:
    lines = f.readlines()

lines = lines[1:]
sample_lines = random.sample(lines, 20)

references = []
for line in sample_lines:
    parts = line.strip().split(';')
    if len(parts) >= 4:
        title = parts[1].strip()
        author = parts[2].strip()
        year = parts[3].strip()
        references.append(f"{author}. {title} - {year}")

with open(output_file, 'w', encoding='utf-8') as f:
    for i, ref in enumerate(references, start=1):
        f.write(f"{i}. {ref}\n")

print("The bibliography-references.txt file was created successfully.")