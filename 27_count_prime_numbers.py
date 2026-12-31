count_prime = 0
for num in range(2, 51):
     count = 0
     for i in range(1 , num +1):
         if num % i == 0:
             count = count+1
     if count == 2:
         count_prime = count_prime + 1
print("prime numbers count:",count_prime)
