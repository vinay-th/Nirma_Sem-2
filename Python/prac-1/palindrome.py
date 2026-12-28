num = int(input("Enter a number to check if palindrome: "))

temp = num
rem = 0
rev = 0

while(temp > 0):
    rem = temp % 10
    rev = rev * 10 + rem
    temp = int(temp / 10)

if(num == rev):
    print("Number is palindrome")
else:
    print("Number is not palindrome")