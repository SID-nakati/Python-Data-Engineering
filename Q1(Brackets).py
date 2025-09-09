# Q1) A sequence of brackets is balanced if the following conditions are met:
# It contains no unmatched brackets. The subset of brackets enclosed within the confines of a
# matched pair of brackets is also a matched pair of brackets. Given n strings of brackets,
# determine whether each sequence of brackets is balanced. If a string is balanced, return YES.
# Otherwise, return NO.
# Function Description
# Complete the function isBalanced .
# isBalanced has the following parameter(s):
# string s: a string of brackets
# Returns
# string: either YES or NO
def isBalanced(s):
    stack = []
    bracket_map = {')': '(', '}': '{', ']': '['}    
    for char in s:
        if char in bracket_map.values():
            stack.append(char)                  # Add [{( brackets
        elif char in bracket_map:
            if not stack or stack[-1] != bracket_map[char]:  # check if Brackets are closed are not 
                return "NO"
            stack.pop()
    
    return "YES" if not stack else "NO"
# Example Usage
t1 = '[()]'
t2 = '[()}]'
print(f"{t1} is Balanced\n",isBalanced(t1))
print(f"{t2} is Balanced\n",isBalanced(t2))
print("Enter your String ")
s = input()
print(isBalanced(s))

    