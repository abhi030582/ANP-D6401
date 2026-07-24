for i in range(1,10,1):
    print(i)
    
while True:
    name = input("Enter your name (type 'exit' to stop): ")

    if name.lower() == "exit":
        break
    print("Welcome,", name)
