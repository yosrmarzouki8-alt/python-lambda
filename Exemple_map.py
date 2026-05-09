l1=[1,2,3,4,5,6,7,8,9]
print(list(map(lambda x :x%2==0 ,l1)))

#exemple 1
l1=[1,2,3,4,5]
l=[]
for i in l1:
    l.append(i**3)
print(l)

#exemple 2
l1=[1,2,3,4,5]
def cube(i):
    return i**3
l=list(map(cube,l1))
print(l)


#exemple 3
l1=[1,2,3,4,5]
l3=list(map(lambda x:x**3,l1))
print(l3)