import json
with open("test.txt","w") as file:
    file.write("Hello World\n")
    file.write("I am learning python\n")
with open("test.txt","r") as file:
    for line in file:
        print(line.strip())
with open("test.txt","a") as file:
    file.write("added an extra line\n")
    file.write("added 2nd extra line")
with open("test.txt","r") as file:
    for line in file:
        print(line.strip())

tests = [
    {"id": "TC001", "status": "Passed"},
    {"id": "TC002", "status": "Failed"}
]
with open("test.json","w") as file:
    json.dump(tests,file)
with open("test.json","r") as file:
    loaded = json.load(file)
    print(loaded)
    for test in loaded:
        print(test["id"],test["status"])
