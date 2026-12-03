import csv

with open('28.csv','r+') as file:
    content = csv.reader(file)
    for row in content:
        print(row)
