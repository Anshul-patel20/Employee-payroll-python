def add(a, b):
    return a + b

print(add(10, 20))

d= lambda c: c*4
print(d(8))



def moj(func,a):
    return func(a)

print(moj(lambda x:x+x,9))

def calculate(operate,a,b):
    return operate(a,b)

result = lambda x,y:x+y
print(calculate(result,4,5))


print(d(5))

nums=[2,3,4,5]

cubes=list(map(lambda x:x**3,nums))
print(cubes)

prices = [100, 200, 300, 400]
gst=list(map(lambda x: x+x*(18/100),prices))
print(gst)

b=list(filter(lambda x:x>250,gst))
print(b)