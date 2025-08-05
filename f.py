a = 0
b = 1
n = int(input("enter the number of terms: "))
count = 1

while count <= n:
    print(a)
    a, b = b, a + b
    count += 1
