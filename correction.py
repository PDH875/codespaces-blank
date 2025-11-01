# Strip and title take out the excessive spaces and capitilizes every first letter.
name = input("What's your name? ").strip().title()

# Makes the input split into two different parts.
first, last = name.split(" ")

# Tells the computer to say hello to the first part of the input.
print(f"Hello, {first}.")