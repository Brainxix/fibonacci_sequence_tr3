""" Write the code to print the first n terms of a fibonacci sequence
The Fibonacci sequence is a series of numbers where each number is the sum of the two preceding ones,
 usually starting with 0 and 1. 

 line 6 asks the user to input the number of terms they want to see in the Fibonacci sequence.
 lines 7 and 8 initialize the first two terms of the sequence, a and b, to 0 and 1 respectively.
 
 The for loop runs n times, where n is the number of terms specified by the user.
 print(a, end=" ") prints the current term a followed by a space, without moving to a new line.
 a, b = b, a + b updates the values of a and b for the next iteration.
  a takes the value of b, and b takes the value of the sum of a and b (the next term in the sequence).
"""
n = int(input("Enter the number of terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b