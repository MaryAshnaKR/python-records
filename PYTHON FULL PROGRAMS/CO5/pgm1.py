roll = input("Enter Roll Number: ")
name = input("Enter Name: ")
age = input("Enter Age: ")
 
with open("student.txt", "w") as file:
    file.write("Roll Number: " + roll + "\n")
    file.write("Name: " + name + "\n")
    file.write("Age: " + age + "\n")
 
print("Student details saved to student.txt")
