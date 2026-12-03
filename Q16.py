# Assignment No. 4
# Question No. 16
# Python Programming Assignment - B.Tech CSE (2nd Year)

def greatest(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    return c
print("Greatest:", greatest(15,28,20))
