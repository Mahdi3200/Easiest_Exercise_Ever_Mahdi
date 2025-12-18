# Task1
def print_numbers(n):
    for i in range(n, 0, -1):

        print(i)


print_numbers(6)


# Task2
def print_even(n):
    if n % 2 == 0:
        print("True")
    else:
        print("False")


print_even(7)

# Task3


def positive_number():
    count = 0
    while True:
        num = int(input("Enter a number"))
        if num < 0:
            break
        count += 1
    return count


result = positive_number()
print(result)


# Task4

for i in range(1, 100):
    if i % 7 == 0:
        print(i)


# Task5
num = int(input("enter a mark"))
if num >= 50:
    print("Pass")
else:
    print("Fail")
# Task6


def find_largest(numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest


print(find_largest([3, 8, 2, 10, 5]))


# Task7

for i in range(1, 100):
    if i % 3 == 0:
        print(i)
