nums = [1,2,3,4,5,6,7]
k = 3

n = len(nums)
k %= n

# Reverse entire list
nums.reverse()

# Reverse first k elements
nums[:k] = reversed(nums[:k])

# Reverse remaining elements
nums[k:] = reversed(nums[k:])

print(nums)
