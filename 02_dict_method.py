marks ={
    "Harry": 100,
    "Shubham":50,
    "Rohit": 20,
    0: "Harry"
}
print(marks.items())
print(marks.keys())
print(marks.values())

marks.update({"Harry":99, "Renuka":100})
print(marks)

print(marks.get("Harry"))

print(marks.get("Harry2")) #Prints none 
print(marks["Harry2"]) #Returns an error