class Employee:
    name = "Harry"
    language = "py" # This is class attribute 
    salary = 1200000

harry = Employee ()
harry.language = "JavaScript" #This is a instance attribute
print (harry.language, harry.salary)