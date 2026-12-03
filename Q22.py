# Assignment No. 4
# Question No. 22
# Python Programming Assignment - B.Tech CSE (2nd Year)

def largest_element(numbers):
    largest=numbers[0]
    for value in numbers:
        if value>largest:
            largest=value
    return largest
print("Largest:", largest_element([12,45,23,67,34]))
