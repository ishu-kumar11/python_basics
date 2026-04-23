#Lesson 2: if-else, if, elif in python

# age = int(input("ENTER YOUR AGE: "))

# if(age<=18):
#     print("You cannot vote")
# else:
#     print("You can vote")
    
    
password = input("Enter password: ")

if password == "1234":
    print("Access granted")
else:
    print("Access denied")
    
    
    
age = 20
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Entry denied")