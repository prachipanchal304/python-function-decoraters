def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():
    return input("Enter a message: ")

print("Result:", myfunction())