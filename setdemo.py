set1 ={5,1,8,2,5,9,2}
print(type(set1))
print(set1)#1,2,5,8,9

set1.add(3)
print(set1)

set1.discard(10)
print(set1)
set1.pop()
print(set1)

set1.update([14,0,1,4])
print(set1)

list1 =["a","b","c"]
list2 =["e","f","g"]
list1.extend(list2)
print(list1)
