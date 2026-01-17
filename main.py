import random as r
numbers=[]

def filling():
    n=int(input("How many numbers do you want?\n"))
    for i in range (n):
        numbers.append(r.randint(-10, 10))
def kadane():
    current_sum=0
    max_sum=-30
    for i in numbers:
        current_sum+=i
        if current_sum<0:
            current_sum=0
        if current_sum>max_sum:
            max_sum=current_sum
    return max_sum
filling()
max_sum=kadane()
print(f"numbers: {numbers}\nMax sum: {max_sum}")