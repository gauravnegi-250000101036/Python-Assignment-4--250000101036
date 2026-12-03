# Assignment No. 4
# Question No. 32
# Python Programming Assignment - B.Tech CSE (2nd Year)

def add_numbers(*args):
    total=0
    for number in args:
        total+=number
    return total
print("Sum:", add_numbers(10,20,30,40))
