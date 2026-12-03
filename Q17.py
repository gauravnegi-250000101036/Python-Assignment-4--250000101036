# Assignment No. 4
# Question No. 17
# Python Programming Assignment - B.Tech CSE (2nd Year)

def factorial(number):
    result=1
    for i in range(1,number+1):
        result*=i
    return result
print("Factorial:", factorial(5))
