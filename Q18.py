# Assignment No. 4
# Question No. 18
# Python Programming Assignment - B.Tech CSE (2nd Year)

def is_prime(number):
    if number<=1:
        return False
    for i in range(2,int(number**0.5)+1):
        if number%i==0:
            return False
    return True
n=17
print(n, "is prime:", is_prime(n))
