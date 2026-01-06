a = eval(input())
b = eval(input())

for key in a:
    if key not in b:
        print(key, end=" ")


