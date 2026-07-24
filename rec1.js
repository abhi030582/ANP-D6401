def print_numbers(n):
    if n > 5: #base condition
        return
    print(n)
    print_numbers(n + 1)

print_numbers(1) # 1 2 3 4 5 
