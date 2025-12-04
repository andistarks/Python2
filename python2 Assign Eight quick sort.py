


'''
What is the time complexity of the Quick Sort algorithm, and how would you implement it in Python?
Give an example
'''

def quick_sort(A):
      quick_sort2(A, 0, len (A) - 1)  # this is the wrapper for recursion with low index and high index

def quick_sort2(A, low, hi):
    if low >= hi:  #  if list has 1 or 0 elements, it's already sorted
        return
    if low < hi:
        p  = partition(A, low, hi) # pivot for the list to rearrange elements
        quick_sort2(A, low, p-1) # sort items to left of  the pivot
        quick_sort2(A, p + 1 , hi)# sort items to right of  the pivot

def get_pivot(A, low, hi): #Picks a pivot using the median-of-three strategy:
 mid = (hi + low) // 2
 s = sorted([A[low], A[mid], A[hi]]) # sort first, middle, last values
 if s[1] == A[low]:
  return low
 elif s[1] == A[mid]:
  return mid
 return hi


def partition(A, low, hi):
    pivotIndex = get_pivot(A, low, hi)
    pivotValue = A[pivotIndex]
    A[pivotIndex], A[low] = A[low], A[pivotIndex]  # move pivot to start
    border = low #start  border pointer which is last position on left side

    for i in range(low, hi + 1):
        if A[i] < pivotValue:   # element belongs to left side
            border += 1
            A[i], A[border] = A[border], A[i]
    A[low], A[border] = A[border], A[low]  # put pivot in final position

    return (border)


def quick_selection(x, first, last):  # to find the smallest element in the remaining list and swaps it to the front
    for i in range(first, last):
        minimumIndex = i
        for j in range(i + 1, last + 1):
            if x[j] < x[minimumIndex]:
                minimumIndex = j
        if minimumIndex != i:
            x[i], x[minimumIndex] = x[minimumIndex], x[i]


A = [5, 9, 1, 2, 4, 8, 6, 3, 7]
print(A)
quick_sort(A)
print(A)