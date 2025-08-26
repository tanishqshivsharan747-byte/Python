num = float(input("Enter a number: "))
double_num = num * 2
print("The doubled number is: ",double_num)

# Concatenate "Hello" with your name, Slice the first 3 characters.
name = str(input("Enter your name: "))
message = "Hello " + name[:3]
print(message)

# Use boolean logic to check if someone is eligible to vote (age ≥ 18).
age = int(input("Enter your age: "))
if age >= 18: 
    print("You are eligibal to vote")
else:
    print("Your are not eligible to vote!")
