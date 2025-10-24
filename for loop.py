numbers = [12,45,23,67,89,34]
max_num = numbers[0]
for n in numbers:
    if n > max_num:
        max_num = n
        print("Largest number:", max_num)