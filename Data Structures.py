from pip._internal.models import index

browsers = ["Chrome", "Firefox"]
browsers.append("Edge")
print(browsers[2])
browsers[2] = "safari"
print(browsers)
browsers.insert(2, "opera")
print(browsers)
browsers.remove("opera")
print(browsers)
browsers.pop(2)
print(browsers)
browsers.pop()
print(browsers)
test_cases = ["TC001", "TC002", "TC003"]
print(len(test_cases))
print("chrome".casefold() in [browser.casefold() for browser in browsers])
"""Perform these tasks:
1. Print the first test case.
2. Add "TC004" using append().
3. Change "TC002" to "TC005".
4. Remove "TC003".
5. Print the final list.
6. Print the total number of test cases."""
test_cases = ["TC001", "TC002", "TC003"]
print(test_cases[0])
test_cases.append("TC004")
test_cases[1] = "TC005"
test_cases.remove("TC003")
print(test_cases)
print(len(test_cases))
#Tupple
test_cases = ("TC001", "TC002", "TC003")
print(len(test_cases))
print(test_cases.index("TC003"))
#dict
test_cases = {
    "Id": "TC002", "name": "login_test", "status": "Passed", "browser": "chrome"
}
print(test_cases)
print(test_cases["Id"])
#add in the string
s = "Hello World"
new = s[:5]+ " Python" + s[5:]
print(new)

