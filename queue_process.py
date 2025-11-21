from collections import deque

words = input("🔼 ").split()

# The queue must be inverted as the example
queue = deque(reversed(words))

print("🔽", queue)

for word in queue:
    if 'o' in word.lower():
        print("🔽", word)
