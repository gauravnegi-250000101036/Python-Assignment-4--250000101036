# Assignment No. 4
# Question No. 19
# Python Programming Assignment - B.Tech CSE (2nd Year)

def palindrome(text):
    return text==text[::-1]
word="madam"
if palindrome(word):
    print("The string is a Palindrome")
else:
    print("The string is not a Palindrome")
