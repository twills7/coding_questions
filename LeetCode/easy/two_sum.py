from ast import List


def twoSum(nums, target):
    # Initialize a map to store the complement of each index
    two_sum_map = {}
    for i in range(len(nums)):
        complement = target - nums[i] # Calculate waht we need to find to sum
        if complement in two_sum_map:
            return [two_sum_map[complement], i]
        two_sum_map[nums[i]] = i
    return [] # runs in O(n) since each look up is in O(1)
    
if __name__ == "__main__":

    # Test Case
    def test_case(test_num, nums, target, output):

        if twoSum(nums, target) == output:
            print(f"Test Case {test_num} passed")
        else:
            print(f"Test Case {test_num} failed")

    test_case(1, [2,7,11,15], 9, [0,1])
    test_case(2, [3,2,4], 6, [1, 2])
    test_case(3, [3, 3], 6, [0,1])