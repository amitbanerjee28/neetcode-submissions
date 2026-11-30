class Solution:
    def findMin(self, nums: List[int]) -> int:
        if not nums:
            raise ValueError("Input should be number array")

        left = 0 
        right = len(nums) -1

        while left < right:
            mid = left + (right -left)//2
            if nums[mid]> nums[right]:
                left = mid+1
            else:
                right = mid
        return nums[left]
        