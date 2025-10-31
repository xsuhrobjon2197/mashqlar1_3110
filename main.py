#1-misol
i = 1
for i in range(1,11):
    print(i)

#2-misol
for i in range(10, 0,-1):
    print(i)

#3-misol
n = int(input("son kirit: "))

for i in range(1,n):
    if i % 2 == 0:
        print(i)

#4-misol
n = int(input("son kirit: "))

for i in range(2,n):
    if i % 2 != 0:
        print(i)

#5-misol
n = int(input("son kirit: "))
sum = 0
for i in range(1,n):
    sum += i

print(sum)
