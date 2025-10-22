number = 6789

n1 = number // 100

n2 = number % 100 // 10

n3 = number % 10

n4 = number % 100 // 10

result = n1 + n2 + n3 + n4

print (n1, n2, n3, n4, sep = "-", end = "=")

print(result)