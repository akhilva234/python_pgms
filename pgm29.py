import csv

with open('random-data.csv','r+') as file:
    content = csv.reader(file)

    for row in content:
        print(row[0],row[2])