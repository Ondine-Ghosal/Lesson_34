def mergeSorting(A):
    if len(A) > 1:
        mid = len(A) // 2
        left = A[:mid]
        right = A[mid:]
        mergeSorting(left)
        mergeSorting(right)
        i = 0
        j = 0
        k=0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                A[k] = left[i]
                i += 1
            else:
                A[k] = right[j]
                j += 1
            k += 1

        while i < len(left):
            A[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            A[k] = right[j]
            j += 1
            k += 1

a = [59, 87, 65, 43, 23, 17, 84, 90]
print("Unsorted Array: {}".format(a))
mergeSorting(a)
print("Sorted Array: {}".format(a))