x = float(input("What is x? "))
y = float(input("What is y? "))

# The 2 is there to tell the computer how many places after the 0 do you want to round to. Ex: 0.67 not O.6.
z = round(x / y, 2)
print(z)