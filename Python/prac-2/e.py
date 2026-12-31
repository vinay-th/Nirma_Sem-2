# Write a Python program to generate a student's grade report by
# accepting the roll number and marks (out of 100) in five courses,
# calculating the percentage, and displaying the corresponding grade
# using appropriate control statements.

grades = {
    "Maths" : int(input("Enter Maths marks: ")),
    "Science" : int(input("Enter Science marks: ")),
    "English" : int(input("Enter English marks: ")),
    "History" : int(input("Enter History marks: ")),
    "Civics" : int(input("Enter Civics marks: "))
}

total = len(grades) * 100

def get_sum(grades):
    sum = 0

    for grade in grades.values():
        sum += grade
    return sum

def get_per(grades):
    return get_sum(grades) / total * 100

print(grades)
print(f"Total received marks of student is: {get_sum(grades)}")
print(f"Percentage of student is: {get_per(grades)}")

percentage = get_per(grades)

if(percentage >= 80 and percentage <= 100):
    print(f"Grade received is A")
elif(percentage >= 60 and percentage <= 79):
    print(f"Grade received is B")
elif(percentage >= 50 and percentage <= 59):
    print(f"Grade received is C")
elif(percentage >= 40 and percentage <= 49):
    print(f"Grade received is A")
else:
    print(f"Grade received is F")
