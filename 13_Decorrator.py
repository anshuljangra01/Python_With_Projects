def changeCase(func):
    def myinner(x):
        return func(x).upper()
    return myinner

def addgreeting(func):
    def myinner():
        return "hello"
@changeCase
@addgreeting

