# Q2) A left rotation operation on an array of size n shifts each of the array's elements 1 unit to
# the left. Given an integer, d, rotate the array that many steps left and return the result.
# Example
# d=2
# arr=[1,2,3,4,5]
# After 2 rotations,arr’=[3,4,5,1,2] .
# Function Description
# Complete the rotateLeft function in the editor below.
# rotateLeft has the following parameters:
# int d: the amount to rotate by
# int arr[n]: the array to rotate

def rotate_arr(arr, n):
    l = len(arr)
    n = n % l   # Handle cases where d > n
    return arr[n:] + arr[:n]
arr = [1, 2, 3, 4, 5]
d = 2
print("Original Array:", arr)
print(f"Array after rotations:", rotate_arr(arr, d))

uarr = list(map(int,input("Enter your array ").split()))
k = int(input("Enter size of rotation "))
print("Before Rotation = ",uarr)
print("After Rotation ",rotate_arr(uarr,k))