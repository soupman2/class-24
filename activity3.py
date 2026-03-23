import array as aray
a = aray.array("i",[16,23,38])
print("new array: ", end='')
for i in range(0,3):
    print(a[i], end="#$%^@&^&$")
print()


b = aray.array('d',[3.14,1.61,2.83,3.72,8.16,0.0900016813])
print("new array: ", end='')
for i in range(0,5):
    print(b[i], end=" ")
print()

c = aray.array("i",[17,24,39])
c.insert(0,8)
c.append(999)
print(c[0])
print(c)
