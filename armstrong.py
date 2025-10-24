num=int(input("Enter a number:"))
sum=0
for digit in str(num):
    sum+=int(digit)**3
    if sum==num:
        print("Armstrong Number")
    else:
        print("Not an Amstrong Number")