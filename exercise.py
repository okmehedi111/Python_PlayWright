#1
words = ["Apple", "Banana", "Avocado", "Cherry", "Apricot", "berry"]
result = [w for w in words if w.lower().startswith("a")]
print(result)
#2
score = "73"
score = int(score)
result = "pass" if score >= 60 else "fail"
print(score,":", result)
#3
numbers = [1, 2, 3, 4, 5, 6]
even = []
sum = 0
for i in numbers:
    if i % 2 == 0:
        even.append(i)
        sum += i
print(f"Even numbers: {even} Sum: {sum}")

#4
def safe_divide(a, b):
    try:
        a = float(a)
        b = float(b)
        return a / b
    except ZeroDivisionError:
        raise ZeroDivisionError("can't divide by zero")
    except ValueError:
        raise ValueError("Input is not a number")
print(safe_divide(2,3))
print(safe_divide(2,0))
print(safe_divide("abc",5))





