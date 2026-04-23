# Write to file
with open("test.txt", "w") as file:
    file.write("Hello Ishu\n")
    file.write("Learning file handling step by step")

# Read from file
with open("test.txt", "r") as file:
    content = file.read()
    print(content)