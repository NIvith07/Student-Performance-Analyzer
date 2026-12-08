name = input("Enter student's name: ")
maths = float(input("Enter maths mark: "))
physics = float(input("Enter physics mark: "))
chemistry = float(input("Enter chemistry mark: "))
english = float(input("Enter english mark: "))
cs = float(input("Enter computer science mark: "))
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer Science"]
marks = [maths, physics, chemistry, english, cs]

highest = max(marks)
position = marks.index(highest)

print("Highest scoring subject:", subjects[position])
print("Highest mark:", highest)
total = maths + physics + chemistry + english + cs
percentage = (total / 500) * 100

print("Total mark:", total, "/ 500")
print("Percentage:", percentage, "%")

if total<250:
    print("Fail")
else:
    print("Pass")

if percentage>=90:
    print("O (Outstanding)")
elif percentage>=89:
    print("A+")
elif percentage>=79:
    print("A")
elif percentage>=69:
    print("B+")
elif percentage>=59:
    print("B")
elif percentage>=49:
    print("C")
elif percentage>=44:
    print("P")
else:
    print("F")

    

