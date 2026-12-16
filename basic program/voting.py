 
age = int(input("Enter your age: "))

if age <= 0:
    print("Invalid age! Please enter a valid age.")

elif age >= 18:
    print("You are an adult and eligible to vote.")

elif age >= 3:
    print("You are a child and not eligible to vote.")

else:
    print("You are a baby and not eligible to vote.")
    
