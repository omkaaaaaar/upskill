# # Problem 1 - Even or Odd
# n = int(input("Enter a number: "))  # always first get the value, then and only then pass it into the function
# def even_or_odd(n):
#     if n % 2 == 0:
#         return("Even")  # Return passes the value back to the function, every single time when the function is called, while print doesn't pass it only prints the value
#     else:
#         return("Odd") 
# print(even_or_odd(n))

# # print() -> displays output; return() -> gives a value back


# # Problem 2 - Find the largest Number, without max()
# a = int(input("Enter First Number: "))
# b = int(input("Enter Second Number: "))

# def larger(a, b):
#     if a > b:
#         return a
#     else:
#         return b   # for a == b, if a > b = ❌, then the b automatically gets print, and it doesn't matter if b prints, cause of them are equal

# print(larger(a, b))

# for 3 digits
a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

def largest_of_three(a, b, c):
    if  a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print(largest_of_three(a, b, c))


# Problem 3 - Sum of First N Numbers