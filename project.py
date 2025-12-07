str="codingal"
for s in str:
    print(s)

for i in range(0,11,1):
    print(i)

adj=["red","healthy","tasty"]
fruits=["apple","banana","mango"]
for x in adj:
    for y in fruits:
        print(x,y)

i=10
while i<20:
    print(i)
    i+=1

for i in range(1,11):
    print(f"23 x {i} = {23 * i}")

n = int(input("Enter number: "))
for i in range(1, n):
    for j in range(i):
        print("*", end="")
    print()

total_sum=sum(range(1,11))
print("The sum is", total_sum)

prime_number = int(input("Enter your number: "))
if prime_number > 1:
    is_prime = True
    for i in range(2, int(prime_number**0.5) + 1):
        if (prime_number % i) == 0:
            print(f"{prime_number} is not a prime number")
            is_prime = False
            break
    if is_prime:
        print(f"{prime_number} is a prime number")
else:
    print("Prime can only be positive numbers greater than 1")
