def sum_of_digits(num):
    res = 0
    rem = 0

    while(num > 0):
        rem = num % 10
        res += rem
        num = num // 10

    return res

def prod_of_digits(num):
    res = 1
    rem = 0

    while(num > 0):
        rem = num % 10
        res *= rem
        num = num // 10

    return res

num = int(input("Enter a number: "))

sum = sum_of_digits(num)
prod = prod_of_digits(num)

if(sum + prod == num):
    print("The number is a special number")
else:
    print("The number is not a special number")