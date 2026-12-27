class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums.sort()
        biggest = 1
        temp = 1
        for i in range(len(nums)-1):
            if nums[i] + 1 == nums[i+1]:
                temp +=1
            elif nums[i] == nums[i+1]:
                pass
            else:
                biggest = max([biggest, temp])
                temp = 1
        biggest = max([biggest, temp])
        return biggest