test_id = "TC001"
browser = "Chrome"
status = "Passed"
print(f"TestId: {test_id},Test Browser:{browser} status: {status}")
"""Perform these operations:
1. Remove surrounding spaces.
2. Convert the result to uppercase.
3. Replace "FAILED" with "PASSED".
4. Print the final result."""
test_result = "  login test failed  "
print(test_result.strip().upper().replace("FAILED", "PASSED"))

"""Perform these tasks:
1. Check whether file_name ends with .json.
2. Check whether test_id starts with TC.
3. Count how many times "test" appears in file_name.
4. Join all browsers using " | " as the separator."""
file_name = "login_test_report.json"
test_id = "TC001"
browsers = ["Chrome", "Firefox", "Edge"]
print(file_name.endswith(".json"))
print(test_id.startswith("TC"))
print(file_name.count("test"))
print(",".join(browsers))

