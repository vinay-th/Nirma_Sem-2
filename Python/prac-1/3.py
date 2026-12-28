# 3. Accept a positive integer n and calculate the sum of the first
# n natural numbers using a while loop.

num = int(input("Enter a number: "))
sum = 0

# for i in range(num + 1):
#     sum += i

i = 1

while(i <= num):
    sum += i
    i += 1

print("The sum of num till", num, " is ", sum)