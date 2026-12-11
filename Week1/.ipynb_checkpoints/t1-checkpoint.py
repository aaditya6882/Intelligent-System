student_name="Aaditya Acharya"
city="Kathmandu"
age=20
print("My name is", student_name, "I am", age, "years old and I live in", city)
print()

name=input("Enter your name: ")
age=int(input("Enter your age: "))
print("Hello", name, "you are", age, "years old.")
print()

number1=int(input("Enter first number: "))
number2=int(input("Enter second number: "))
sum=number1+number2
print("The sum of", number1, "and", number2, "is", sum)
difference=number1-number2
print("The difference of", number1, "and", number2, "is", difference)
product=number1*number2
print("The product of", number1, "and", number2, "is", product)
quotient=number1/number2
print("The quotient of", number1, "and", number2, "is", quotient)
print()

number=int(input("Enter a number to check if it is positive negative or zero: "))
if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

print()
marks=int(input("Enter your marks: "))
if marks >= 40:
    print("Passed")
else:
    print("Failed")

print()

name=input("Enter your name: ")
marks1=int(input("Enter your marks in first subject: "))
marks2=int(input("Enter your marks in second subject: "))
marks3=int(input("Enter your marks in third subject: "))
total_marks=marks1+marks2+marks3
average_marks=total_marks/3
print("Hello", name, "your total marks are", total_marks, "and your average marks are", average_marks)
if average_marks >= 40:
    print("You have passed.")
else:
    print("You have failed.")
