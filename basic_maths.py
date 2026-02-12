# Count digits in a number
# Brute force approach
class solution:
    def count_digits(self, N):
        count = 0
        while N>0:
            count = count +1
            N=N//10
        return count
if __name__ == "__main__":
    sol = solution()
    N=int(input("Enter N: "))
    print("Number of digits are: ", sol.count_digits(N))
    
# Optimal Approach
import math
class solution:
    def count_digits(self, n):
        count = int(math.log10(n) +1)
        return count
if __name__ == "__main__":
    sol = solution()
    n=int(input("Enter n: "))
    print("Number of digits: ", sol.count_digits(n))


# Reverse digits of a number
class solution:
    def reverse_num(self, n):
        n = str(n)
        n = n[::-1]
        return n
if __name__ == "__main__":
    sol=solution()
    n=input('enter n: ')
    print('Reverse of ', n, 'is: ', sol.reverse_num(n))
    
    
#Finding the GCD of 2 numbers
n=int(input('Enter the number 1: '))
m=int(input('Enter the number 2: '))
for i in range(1, min(n,m)+1):
    if n%i == 0 and m%i == 0:
        print(i)


# Check if a number is Armstrong Number or not
n=int(input('Enter the number: '))
sum = 0
for i in str(n):
    sum += int(i)**len(str(n))
print('The result is: ', sum)
print(n == sum)


#Print all Divisors of a given Number
n=int(input('Enter the number: '))
for i in range(1, n+1):
    if n%i == 0:
        print(i)