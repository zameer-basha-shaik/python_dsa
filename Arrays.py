class Solution:
    def addDigits(self, num):
        #your code goes here
        if num<10:
            return num
        digitsum = 0
        while num!=0:
            digitsum+=num%10
            num//=10
        if digitsum < 10:
            return digitsum
        
        return self.addDigits(digitsum)

    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if k > n:
            k = k%n
        elif k == n:
            return
        temp = nums[:k]
        for i in range(n-k):
            nums[i] = nums[k+i-1]
        nums[k-1:] = temp[:]
        return nums
    def rotateArray(self, nums, k: int) -> None:
        n = len(nums)
        if k > n:
            k = k%n
        elif k == n:
            return
        temp = nums[:k]
        for i in range(k,n):
            nums[i-k] = nums[i]
        nums[n-k:] = temp[:]
        return nums
    def singleNumber(self, nums: list[int]) -> int:
        freq = {}
        for num in nums:
            if num in freq:
                freq.pop(num)
            else:
                freq[num] = 1
        for value in freq.keys():
            return value
    def unionArray(self, nums1, nums2):
        union = []
        n1 = len(nums1)
        n2 = len(nums2)

        i = 0
        j = 0

        while i < n1 and j < n2:
            if nums1[i] < nums2[j]:
                union.append(nums1[i])
                i+=1
            elif nums2[j] < nums1[i]:
                union.append(nums2[j])
                j+=1
            else:
                union.append(nums1[i])
                i+=1
                j+=1
        while i < n1:
            union.append(nums1[i])
            i+=1
        while j < n2:
            union.append(nums2[j])
            j+=1
        return union
    def Leaders_array(self,nums:list[int])->list:
        n = len(nums)
        max = nums[-1]
        leaders = []
        leaders.append(nums[-1])
        for i in range(n-1, -1,-1):
            if nums[i] > max:
                leaders.append(nums[i])
                max = nums[i]
        return leaders



sol = Solution()
print(sol.Leaders_array([15,14,3,2,5,7,1]))


        


