# Pattern-1: Rectangular Star Pattern
class solution:
    def pattern1(self, N):
        for i in range(N):
            for j in range(N):
                print("*", end=" ")
            print()
sol = solution()
N=int(input("Enter the size of the pattern: "))
sol.pattern1(N)


#Pattern 2 - right angled triangle star pattern
class solution:
    def pattern2(self, N):
        for i in range(N):
            for j in range(i+1):
                print('*', end=" ")
            print()
sol = solution()
N = int(input("Enter the size of the pattern: "))
sol.pattern2(N)


#Pattern 3 - right angled number pyramid
class solution:
    def pattern3(self, N):
        for i in range(1, N+1):
            for j in range(1, i+1):
                print(j, end=" ")
            print()
if __name__ == "__main__":
    sol = solution()
    N = int(input("Enter the size of the pattern: "))
    sol.pattern3(N)


# Pattern - 4: Right-Angled Number Pyramid - II
class solution:
    def pattern4(self, N):
        for i in range(1, N+1):
            for j in range(1, i+1):
                print(i, end=" ")
            print()
if __name__ == "__main__":
    sol = solution()
    N = int(input("Enter the size of the pattern: "))
    sol.pattern4(N)


# Pattern 5: Inverted Right-Angled Triangle Star Pattern
class solution:
    def pattern5(self, N):
        for i in range(N):
            for j in range(N, i, -1):
                print('*', end=" ")
            print()
if __name__ == "__main__":
    sol = solution()
    N = int(input("Enter the size of the pattern: "))
    sol.pattern5(N)


# Pattern - 6: Inverted Numbered Right Pyramid
class solution:
    def pattern6(self, N):
        for i in range(N):
            for j in range(N, i, -1):
                print(N-j+1, end='')
            print()
if __name__ == "__main__":
    sol = solution()
    N = int(input("Enter the size of the pattern: "))
    sol.pattern6(N)


# Pattern - 7: Star Pyramid
class solution:
    def pattern7(self, N):
        for i in range(N):
            for j in range(N-i-1):
                print(" ", end="")
            for j in range(2*i+1):
                print("*", end="")
            print()
if __name__ == "__main__":
    sol=solution()
    N=int(input("Enter the size of the pattern: "))
    sol.pattern7(N)


# Pattern - 8: Inverted Star Pyramid
class solution:
    def pattern8(self, N):
        for i in range(N):
            for j in range(i):
                print(" ", end='')
            for j in range(2*N-(2*i+1)):
                print("*", end='')
            print()
if __name__ == "__main__":
    sol = solution()
    N = int(input("Enter the size of the pattern: "))
    sol.pattern8(N)


# Pattern - 9: Diamond Star Pattern
class Solution:
    # Function to print the erect (upright) pyramid
    def erect_pyramid(self, N):
        for i in range(N):
            # Print spaces before stars
            print(" " * (N - i - 1), end="")
            # Print stars
            print("*" * (2 * i + 1), end="")
            # Print spaces after stars
            print(" " * (N - i - 1))
    
    # Function to print the inverted pyramid
    def inverted_pyramid(self, N):
        for i in range(N):
            # Print spaces before stars
            print(" " * i, end="")
            # Print stars
            print("*" * (2 * N - (2 * i + 1)), end="")
            # Print spaces after stars
            print(" " * i)

if __name__ == "__main__":
    N = int(input("Enter the size of the pattern: "))
    obj = Solution()
    obj.erect_pyramid(N)
    obj.inverted_pyramid(N)