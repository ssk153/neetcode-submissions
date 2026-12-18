class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.mergeSort(nums, 0, len(nums) - 1)

        return nums

    def merge(self, arr, left, mid, right):
        n1 = mid - left + 1
        n2 = right - mid

        arrLeft = [0]*n1
        arrRight = [0]*n2

        for i in range(n1):
            arrLeft[i] = arr[left + i]
        
        for j in range(n2):
            arrRight[j] = arr[mid + j + 1]

        i = 0
        j = 0
        k = left

        while i < n1 and j < n2:
            if arrLeft[i] <= arrRight[j]:
                arr[k] = arrLeft[i]
                i += 1
            else:
                arr[k] = arrRight[j]
                j += 1
            k += 1

        while i < n1:
            arr[k] = arrLeft[i]
            i += 1
            k += 1

        while j < n2:
            arr[k] = arrRight[j]
            j += 1
            k += 1

    def mergeSort(self, arr, left, right):
        if left < right:

            mid = (left + right) // 2
            self.mergeSort(arr, left, mid)
            self.mergeSort(arr, mid + 1, right)
            self.merge(arr, left, mid, right)
    