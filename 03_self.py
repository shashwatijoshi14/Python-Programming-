class Employee:
    name = "Harry"
    language = "py" # This is class attribute 
    salary = 1200000 

    def getInfo (self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    def greet (self):
        print ("Good morning")

harry = Employee ()
harry.language = "JavaScript" #This is a instance attribute
print (harry.language, harry.salary)
Employee.greet (harry)
Employee.getInfo(harry)