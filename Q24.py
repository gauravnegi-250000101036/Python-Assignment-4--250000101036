# Assignment No. 4
# Question No. 24
# Python Programming Assignment - B.Tech CSE (2nd Year)

def count_vowels(text):
    count=0
    for ch in text.lower():
        if ch in "aeiou":
            count+=1
    return count
print("Vowels:", count_vowels("Python Programming"))
