from typing import List


def twoSum(nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
                x = target - nums[i]
                if (x in nums) and (nums.index(x) != i):
                        idx = nums.index(x)
                        return [i,idx]
        return []
                



__init__ = __name__
nums = [2,7,11,15]
target = 9
l = twoSum(nums,target)
print("final list is ", l)


