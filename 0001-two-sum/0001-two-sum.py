
class Solution(object):
    def twoSum(self, nums, target):
        
        map = {}
        for i in range (len(nums)):
            balance = target - nums[i]
            if balance in map:
                return [map[balance], i]

            map[nums[i]] = i

