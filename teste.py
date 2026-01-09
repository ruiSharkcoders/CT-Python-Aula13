x=5
y=4

def somar(a,b):
    teste1 = a + b
    return teste1

z = somar(x,y)
print(z," teste 1")


def somar2(a,b):
    global c 
    c = a + b

somar2(x,y)
print(c," teste 2")


