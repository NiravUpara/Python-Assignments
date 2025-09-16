import hashlib
from collections import Counter

print("=== Exercise 1A: First, Middle, Last Characters ===")
def exercise_1A():
    s = "python"
    first = s[0]
    last = s[-1]
    mid = s[len(s)//2]
    print("Result:", first + mid + last)
exercise_1A()

print("\n=== Exercise 1B: Middle Three Characters ===")
def exercise_1B():
    s = "programming"
    mid = len(s) // 2
    print("Result:", s[mid-1:mid+2])
exercise_1B()

print("\n=== Exercise 2: Insert String in the Middle ===")
def exercise_2():
    original = "hello"
    new_str = "123"
    mid = len(original) // 2
    result = original[:mid] + new_str + original[mid:]
    print("Result:", result)
exercise_2()

print("\n=== Exercise 3: First, Middle, Last from Two Strings ===")
def exercise_3():
    s1 = "hello"
    s2 = "world"
    def fml(s):
        first = s[0]
        mid = s[len(s)//2]
        last = s[-1]
        return first + mid + last
    print("Result:", fml(s1) + fml(s2))
exercise_3()

print("\n=== Exercise 4: Lowercase Letters First ===")
def exercise_4():
    s = "PyThon123"
    lowers = ''.join(c for c in s if c.islower())
    others = ''.join(c for c in s if not c.islower())
    print("Result:", lowers + others)
exercise_4()

print("\n=== Exercise 5: Count Letters, Digits, Symbols ===")
def exercise_5():
    s = "Hello123!@"
    letters = sum(c.isalpha() for c in s)
    digits = sum(c.isdigit() for c in s)
    symbols = sum(not c.isalnum() for c in s)
    print("Letters:", letters, "Digits:", digits, "Symbols:", symbols)
exercise_5()

print("\n=== Exercise 6: Mixed String ===")
def exercise_6():
    s1 = "abc"
    s2 = "12345"
    result = ''
    for a, b in zip(s1, s2):
        result += a + b
    result += s1[len(s2):] + s2[len(s1):]
    print("Result:", result)
exercise_6()

print("\n=== Exercise 7: String Balance Test ===")
def exercise_7():
    s = "abcabc"
    mid = len(s) // 2
    left = s[:mid]
    right = s[mid:]
    print("Result:", all(c in right for c in left))
exercise_7()

print("\n=== Exercise 8: Find All Occurrences (Ignore Case) ===")
def exercise_8():
    s = "HellohelloHELLO"
    sub = "hello"
    s_lower = s.lower()
    sub_lower = sub.lower()
    count = 0
    start = 0
    while True:
        index = s_lower.find(sub_lower, start)
        if index == -1:
            break
        count += 1
        start = index + 1
    print("Result:", count)
exercise_8()

print("\n=== Exercise 9: Sum and Average of Digits ===")
def exercise_9():
    s = "a1b2c3"
    digits = [int(c) for c in s if c.isdigit()]
    total = sum(digits)
    avg = total / len(digits) if digits else 0
    print("Total:", total, "Average:", avg)
exercise_9()

print("\n=== Exercise 10: Count All Characters ===")
def exercise_10():
    s = "hello world"
    print("Result:", dict(Counter(s)))
exercise_10()

print("\n=== Exercise 11: Reverse String ===")
def exercise_11():
    s = "python"
    print("Result:", s[::-1])
exercise_11()

print("\n=== Exercise 12: Last Position of Substring ===")
def exercise_12():
    s = "hellohello"
    sub = "lo"
    print("Result:", s.rfind(sub))
exercise_12()

print("\n=== Exercise 13: Split on Hyphens ===")
def exercise_13():
    s = "2021-09-09"
    print("Result:", s.split('-'))
exercise_13()

print("\n=== Exercise 14: Remove Empty Strings from List ===")
def exercise_14():
    lst = ["abc", "", "def", "", "ghi"]
    print("Result:", [x for x in lst if x])
exercise_14()

print("\n=== Exercise 15: Remove Special Symbols ===")
def exercise_15():
    s = "Hello, World! 123."
    result = ''.join(c for c in s if c.isalnum() or c.isspace())
    print("Result:", result)
exercise_15()

print("\n=== Exercise 16: Keep Only Integers ===")
def exercise_16():
    s = "ab123cd456"
    result = ''.join(c for c in s if c.isdigit())
    print("Result:", result)
exercise_16()

print("\n=== Exercise 17: Find Words with Letters and Numbers ===")
def exercise_17():
    s = "abc 123 abc123 1a2b"
    words = s.split()
    result = [word for word in words if any(c.isalpha() for c in word) and any(c.isdigit() for c in word)]
    print("Result:", result)
exercise_17()

print("\n=== Exercise 18: Replace Special Symbols with # ===")
def exercise_18():
    s = "Hello@World!$123"
    result = ''.join(c if c.isalnum() or c.isspace() else '#' for c in s)
    print("Result:", result)
exercise_18()
