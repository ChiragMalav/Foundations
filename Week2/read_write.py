import csv 

#Reading

with open('students.csv' , newline='') as csvfile:
    reader = csv.reader(csvfile,delimiter=" ",quotechar='"')

    for row in reader:
        print(", ".join(row))

#Writing

with open("students.csv","w",newline="") as file:
    writer = csv.writer(file,delimiter=' ',quotechar='"')

    writer.writerow(["name","marks"])

    writer.writerow(["Rahul", 85])
    writer.writerow(["Aman", 90])
    writer.writerow(["Priya", 78])
    writer.writerow(["Neha", 92])
    writer.writerow(["Rohit", 67])
    writer.writerow(["Simran", 88])
    writer.writerow(["Karan", 76])
    writer.writerow(["Anjali", 95])
    writer.writerow(["Mohit", 81])
    writer.writerow(["Sneha", 89])