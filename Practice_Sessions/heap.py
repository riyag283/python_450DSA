import heapq

heap = []
nums = [5, 3, 8, 4, 1]

print("Building Min Heap step-by-step:\n")

for n in nums:
    heapq.heappush(heap, n)
    print(f"After pushing {n}: {heap}")

while heap:
    x = heapq.heappop(heap)
    print(f"After removing {x}: {heap}")