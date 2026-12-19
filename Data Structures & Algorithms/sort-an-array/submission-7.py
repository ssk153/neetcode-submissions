class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        def swap(arr, n, m):
            arr[n], arr[m] = arr[m], arr[n]

        def lomutoPartition(arr, low, high):
            # Fatal weakness: already sorted arrays
            # will lead to O(n) recursive calls

            p = arr[high]

            i = low - 1

            for j in range(low, high):
                if arr[j] <= p:
                    i += 1
                    swap(arr, i, j)

            # i + 1 points at the index where pivot should be  
            swap(arr, i+1, high)
            return i + 1

        def hoarePartition(arr, low, high):
            # same weakness 
            pIdx = medianOfThree(arr, low, high)
            swap(arr, low, pIdx)
            p = arr[low]

            i = low - 1
            j = high + 1

            while True:
                i += 1
                while arr[i] < p:
                    i += 1
                j -= 1
                while arr[j] > p:
                    j -= 1
                
                if i >= j:
                    return j
                
                swap(arr, i, j)

        def medianOfThree(arr, low, high):
            mid = (low + high) // 2
            
            candidates = [(arr[low], low), (arr[mid], mid), (arr[high], high)]

            candidates.sort(key=lambda x: x[0])
            
            return candidates[1][1]

        def quickSort(arr, low, high):
            if low >= high:
                return

            p = hoarePartition(arr, low, high)

            quickSort(arr, low, p)
            quickSort(arr, p + 1, high)

        quickSort(nums, 0, len(nums) - 1)

        return nums
        
        
