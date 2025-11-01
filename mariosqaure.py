def main():
    print_square(3)
# This function prints the rows of the square
def print_square(size):
    for _ in range(size):
       print_row(size)
# This function prints a single square for every row
def print_row(width):
    print("#" * width)
       

main()