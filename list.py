#List Example
#empty List
prog =[]
print(prog)
print(type(prog))
while True:
    prog_name = input("Enter Program Name")
    prog.append(prog_name)#add element
    length = len(prog) # to find length of the list
    if length==10:
        break
    choice = input("Do u want to continue y/n")
    if choice=="n":
        break
print(prog)
prog.remove("C++")#delete element
print(prog)
prog.clear() #to remove all elements from the list
print(prog)


