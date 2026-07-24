def print_numbers(n):
    if n > 5: #base condition
        return
    print(n)
    print_numbers(n + 1)

print_numbers(10) # 1 2 3 4 5

def number_sum(n):#10
    #base condition
    if n == 0:
        return 0
    return n + number_sum(n-1)
    

result = number_sum(10)
print(result)
