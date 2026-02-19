a=10
b=20
a,b=b,a
print(a,b)


a=10
b=20
c=30
temp=c
c=b
b=a
a=temp
ptint(f"a: {a}, b:{b}, c:{c}")