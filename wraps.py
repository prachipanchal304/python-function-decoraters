import functools
def changecase(func):
    @functools.wraps(func)
    def myinner():
        result = func()     
        return result.upper()  
    return myinner

@changecase
def myfunction():
    return "Have a great day!"

print("Function Name:", myfunction.__name__) 
print("Function Output:", myfunction())       