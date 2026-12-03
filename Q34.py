# Assignment No. 4
# Question No. 34
# Python Programming Assignment - B.Tech CSE (2nd Year)

def count_case(text):
    upper=lower=0
    for ch in text:
        if ch.isupper():
            upper+=1
        elif ch.islower():
            lower+=1
    return upper,lower
u,l=count_case("Hello Python")
print("Uppercase:",u)
print("Lowercase:",l)
