from typing import List

class Solution:
    def removeElement(self, nums: List[int], val: int):
        m = 0
        n = 0
        for i in range(len(nums)):
            if(nums[n] != val and nums[m] != val):
                m = m + 1
                n = n + 1
            else:
                if(nums[m] == val):
                    m = m + 1
                else:
                    temp = nums[n]
                    nums[n] = nums[m]
                    nums[m] = temp
                    m = m + 1
                    n = n + 1
        return nums[0:n]
            



    

if __name__ == '__main__':
    obj = Solution()
    num = obj.removeElement([0,1,2,2,3,0,4,2], 2)
    print("num is ", num)