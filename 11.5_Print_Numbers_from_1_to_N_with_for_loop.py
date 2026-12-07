# Exercise 11.5: Print Numbers from 1 to N
# Objective: Write a Python program that asks the user to enter a positive integer N and prints every number from 1 to N, inclusive.

# Requirements
#     1. Ask the user to enter a positive integer.
#     2. Print numbers starting from 1.
#     3. Continue printing numbers in ascending order.
#     4. Stop when the program reaches N.
#     5. If the user enters zero or a negative number, display an invalid-input message.

n = int(input("Enter a number: "))      #Taking a number as input


if n <= 0:
    print("\nINVALID INPUT!\n")

else:
    for number in range(1, n + 1):
        print(number, end=" ")


#NOTE: I used \n because the output in the terminal looks good to me.