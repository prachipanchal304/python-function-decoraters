def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():
    return input("Enter a message for myfunction: ")

@changecase
def otherfunction():
    return input("Enter a message for otherfunction: ")

print("Output of myfunction:", myfunction())
print("Output of otherfunction:", otherfunction())