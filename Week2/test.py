# 1. Count how often each word appears in to be or not to be .

''' sentence = "to be or not to be"

sentence = sentence.replace(".","")

words = sentence.split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print(frequency)  '''




# 2. Open students.csv and print the rows where marks are above 60.

'''  import csv

with open("students.csv","r",newline="") as csvfile:
    reader = csv.reader(csvfile)

    header = next(reader)

    for row in reader:
        if len(row) < 2:
            continue
        marks = int(row[1])

        if marks>60:
            print(row)  '''




# 3. Write a Rectangle class with width, height and an area() method

class Rectangle:

    def __init__(self,width,height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width*self.height

Rect = Rectangle(10,20)

print(Rect.area())

