
name = input("Enter student name: ")

m1 = int(input("Enter marks in Subject 1: "))
m2 = int(input("Enter marks in Subject 2: "))
m3 = int(input("Enter marks in Subject 3: "))
m4 = int(input("Enter marks in Subject 4: "))
m5 = int(input("Enter marks in Subject 5: "))

total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

print("\n--- Student Result ---")
print("Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage, "%")

if min(m1, m2, m3, m4, m5) < 35:
    print("Result: Fail")
    print("Grade: F")
elif percentage >= 90:
    print("Result: Pass")
    print("Grade: A")
elif percentage >= 75:
    print("Result: Pass")
    print("Grade: B")
elif percentage >= 60:
    print("Result: Pass")
    print("Grade: C")
elif percentage >= 40:
    print("Result: Pass")
    print("Grade: D")
else:
    print("Result: Fail")
    print("Grade: F")
