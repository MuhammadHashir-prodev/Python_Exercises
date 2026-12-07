# Exercise 11: Print Numbers from 1 to N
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
    number = 1                          #Initialise the counter.

    while number <= n:
        print(number, end=" ")
        number += 1                     #Increase the counter by 1.

    print("\n")


#NOTE: I used \n because the output in the terminal looks good to me.