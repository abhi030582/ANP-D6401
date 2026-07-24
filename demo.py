list1 = [1,4,6,8,9,10,11]
print(type(list1))
print(list1)
sum=0
for i in list1:
    sum +=i
print(sum)

even_count=0
odd_count =0
for i in list1:
    if i % 2==0:
        even_count +=1
    else:
        odd_count +=1
print(even_count,odd_count)        
    

set1 = {6,2,8,4,9}
print(set1)
even_count=0
odd_count =0
for i in set1:
    if i % 2==0:
        even_count +=1
    else:
        odd_count +=1
print(even_count,odd_count) 
