


'''

Problem: Reverse a Singly Linked List using Recursion - Choose your own list and reverse it recursively
'''

def reverse(lst):
   if lst == []:  #base case where recursion stops
       return []
   return [lst.pop()] + reverse(lst) # recursive case where function calls itself
        # return [9] + reverse([5,6,7,8])
numbers = [5,6,7,8,9]
        # [9,8,7,6,5] is the reverse of the list

print("The reverse list is: ", reverse(numbers))