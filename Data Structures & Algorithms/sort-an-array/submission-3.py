class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        def merge(arr, l, m , r):
            L, R = arr[l:m+1], arr[m+1:r+1]

            i, j, k = 0, 0, l

            while i < len(L) and j < len(R):
                if L[i] <= R[j]:
                    arr[k] = L[i]
                    i += 1
                else:
                    arr[k] = R[j]
                    j += 1
                k += 1
            
            while i < len(L):
                arr[k] = L[i]
                i += 1
                k += 1
            
            while j < len(R):
                arr[k] = R[j]
                j += 1
                k += 1

        def mergeSort(arr, l, r):
            if l == r:
                return arr
            
            m = (l + r) // 2
            
            mergeSort(arr, l, m)
            mergeSort(arr, m+1, r)
            merge(arr, l, m , r)
            return arr

        return mergeSort(nums, 0, len(nums) - 1)