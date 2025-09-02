
def func1 ():
    global x 
    x = 10
    print(f"A função 1 é: {x}")

def func2 ():
    global x
    x = 20
    print(f"A função 2 é: {x}")

x = 0
func1 ()
func2 ()
print(f"Programa principal: x = {x}")
