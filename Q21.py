# Assignment No. 4
# Question No. 21
# Python Programming Assignment - B.Tech CSE (2nd Year)

def sum_digits(number):
    total=0
    number=abs(number)
    while number>0:
        total+=number%10
        number//=10
    return total
print("Sum of digits:", sum_digits(1234))
