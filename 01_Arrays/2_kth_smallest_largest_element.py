import heapq

def kthSmallestLargest(nums, k):
    max_heap = []
    for num in nums:
        heapq.heappush(max_heap, -num)
        if len(max_heap) > k:
            heapq.heappop(max_heap)
    kth_smallest = -max_heap[0]

    min_heap = []
    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
    kth_largest = min_heap[0]

    return kth_smallest, kth_largest


arr = [5, 6, 7, 2]
k = 3
print(kthSmallestLargest(arr, k))
