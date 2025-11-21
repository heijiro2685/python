import csv

with open('C:\\Users\\kjyos\\OneDrive\\archive\\archive\\paris2024-work\\m100.csv', encoding='UTF-8') as f:
    reader = csv.reader(f)
    for line in reader:
        print(line)
