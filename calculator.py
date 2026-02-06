import sys

print("---Professional Python Calculator---")

# 1.Get the numbers from the user
try:
    num1=float(input("Enter first number:"))
    num2=float(input("Enter second number:"))
except ValueError:
    print("Error:Please enter valid numbers.")
    sys.exit()

# 2.Show the options
print("\nSelect Operation.")
print("1.Add(+)")
print("2.Subtract(-)")
print("3.Muliply(*)")
print("4.Divide(/)")

choice=input("\nEnter choice (1/2/3/4):")

# 3. The Logic
if choice=='1':
    print("Result:", num1 + num2)

elif choice=='2':
    print("Result:", num1 - num2)

elif choice=='3':
    print("Result:", num1 * num2)

elif choice=='4':
    if num2!=0:
       print("Result:", num1 / num2)
    else:
       print("Error:Cannot divide by zero!")


else:
       print("Invalid Input.Please pick 1,2,3,or4.")

             
