###################Loops##########################

num = int(input("enter a num to reverse :"))
rev = 0
while num > 0:
    digit = num % 10
    print("digit :", digit)
    rev = rev * 10 + digit
    num = num / 10
    print("num :", num)
print(rev)    