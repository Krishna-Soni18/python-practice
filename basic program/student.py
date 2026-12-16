a = int(input("Enter your English Marks:"))
b = int(input("Enter your Gujarati Marks:"))
c = int(input("Enter your Hindi Marks:"))

total = a + b + c
percentage = total / 3

print(total)
print(percentage)

if a < 33 or b < 33 or c < 33:
    print("Result:Fail")
elif percentage >= 90:
    print("A+")
elif percentage >= 75:
    print("A")
elif percentage >= 60:
    print("B")
else:
    print("C")
