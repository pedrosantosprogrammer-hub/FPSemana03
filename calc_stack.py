from collections import deque

nums = input("🔼 ").split()
stack = deque(map(int, nums))

print("🔽", stack)

while stack:
    value = stack.pop()
    print("🔽", value * value)
