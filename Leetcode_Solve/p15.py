class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = set()
        nums.sort()
        n = len(nums)

        for i in range(n-2):
            first_num = nums[i]
            required = 0-first_num

            seen = set()
            for j in range(i+1,n):
                second_num = nums[j]
                need = required - second_num
                if need in seen:
                    triplet = (first_num, second_num, need)
                    res.add(triplet)
                seen.add(second_num)
        return [list(t) for t in res]

sol = Solution()
test_input = [-1, 0, 1, 2, -1, -4]
output = sol.threeSum(test_input)

print("Output:", output)

                
