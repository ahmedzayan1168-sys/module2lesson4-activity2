
lower = int(input())
upper = int(input())
print(" prime number between " , lower , " and " , upper , " are "  )
count=0
if lower < 2 :
    print("2")
    count += 1

for number in range ( lower , upper + 1 ) :
# check if the "number" is prime 
    for i in range (2 , number//2 + 1) :
        if number % i  == 0 :
            break 
        if i == number//2 :
            print(number)
            count += 1
print("Total prime numbers found:", count)
