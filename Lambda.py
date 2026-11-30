#lambda (lambda arguments: expression)
Multifly = lambda a,b: a*b
print(Multifly(10,20))
is_even = lambda x: x % 2 == 0
print(f"IS Even= {is_even(5)}") #Check whether a number is even
biger_number = lambda x,y: x if x > y else y
print(f"Bigger number= {biger_number(10,20)}")  #Find the bigger number
numbers = [1, 2, 3, 4, 6]
# for loop
squares = []
for n in numbers:
    squares.append(n ** 2)
# lambda + map()
squares = list(map(lambda n: n ** 2, numbers))
print(squares)   # [1, 4, 9, 16]
even = list(filter(lambda n: n%2 == 0, numbers))
print(even)
# List of strings with numbers
str_numbers = ["2", "5", "11", "46", "7", "30", "9"]
numbers = list(map(int, str_numbers))
print(numbers)
avarage = sum(numbers) / len(numbers)
print(f"avarage: {avarage}")
even = list(filter(lambda n: n%2 == 0, numbers))
print(f"even: {even}")
odd = list(filter(lambda n: n%2 != 0, numbers))
print(f"odd: {odd}")