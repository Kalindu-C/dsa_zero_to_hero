from typing import List

class Solution:
    # def removeDuplicates(self, nums: List[int]) -> int:
    #     for i in range(len(nums)):
    #         num = nums[i]
    #         for j in range(len(nums) - i+1):
    #             print(len(nums))
    #             print("I", i)
    #             print("J", j)
    #             if(nums[j+i+1] == num):
    #                 print("KKKKKKKKKKKk")
    #                 del nums[j+i+i]
    #     return len(nums)

    def removeDuplicates(self, nums: List[int]) -> int:
        i=j=1
        for j in range(len(nums)):
            if(nums[i-1] == nums[j]):
                j = j + 1
            else:
                nums[i] = nums[j]
                i = i + 1
                j = j + 1
        return i
    

if __name__ == '__main__':
    obj = Solution()
    num = obj.removeDuplicates([1,1,2])
    print("num is ", num)








if __name__ == '__main__':
    obj = Solution()
    num = obj.removeDuplicates([1,1,2])
    nums = [1,1,2]
    print("list of numbers ", nums[1:])
    print(num)