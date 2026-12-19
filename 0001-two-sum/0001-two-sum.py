class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dictionary = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in dictionary:
                return [dictionary[diff],i]
            
            dictionary[n] = i

            
'''key : value
2   :  0


i  n
0  2
1  7
2  11
3  15
'''





        