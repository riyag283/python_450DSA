### Quick tips from 01_Arrays

- Reverse an array in place (two-pointer mirror swap): Classic template for reversing any sequence. Walk from both ends toward the center, swapping mirrored indices. Saves `O(n)` extra space that slicing would use and stays `O(n)` time.
  ```python
  for i in range(len(arr)//2):
      arr[i], arr[-i-1] = arr[-i-1], arr[i]
  ```
    Pseudo-steps:
    - set `i = 0`, `j = n-1`
    - while `i < j`: swap `arr[i]` and `arr[j]`, increment `i`, decrement `j`

- Find sum of min and max (pairwise compare to reduce work): Compare elements in pairs so each item is involved in one comparison instead of two. First decide the smaller/larger in the pair, then update global min/max. Useful when asked to minimize comparison count or when data size is large.
  ```python
  lmin, lmax = (a, b) if a < b else (b, a)
  min_x, max_x = min(min_x, lmin), max(max_x, lmax)
  ```
    Pseudo-steps:
    - if `n` even: init `min,max` from first pair; else: `min=max=arr[0]`
    - iterate by pairs `(arr[i], arr[i+1])`
    - within the pair, pick local `lmin,lmax`; update global `min,max`
    - return `min + max`

- Kth smallest and largest (bounded heaps / streaming selection): Maintain heaps capped at `k` elements so memory is `O(k)` and each insert/pop is `O(log k)`. Push negatives into a max-heap to track the k smallest; push positives into a min-heap to track the k largest. Good for streams or very large arrays where full sorting is too expensive.
  ```python
  heapq.heappush(max_heap, -x); 
  if len(max_heap) > k: heapq.heappop(max_heap)
  ```
    Pseudo-steps:
    - for each `x` in array: push `-x` into max-heap; if size > k, pop
    - kth smallest = `-max_heap[0]`
    - for each `x` in array: push `x` into min-heap; if size > k, pop
    - kth largest = `min_heap[0]`

- Sort 0s, 1s, 2s (Dutch National Flag / three-pointer partition): Partition array into three regions in one pass with `low`, `mid`, `high`. Move `mid` through the array; send 0s to the front (swap with `low` and grow both) and 2s to the back (swap with `high` and shrink `high` without advancing `mid` until inspected). Everything between `low` and `mid` is 1s, so the array sorts in `O(n)` time and `O(1)` space.
  ```python
  if arr[mid]==0: arr[low],arr[mid]=arr[mid],arr[low]; low+=1; mid+=1
  elif arr[mid]==1: mid+=1
  else: arr[mid],arr[high]=arr[high],arr[mid]; high-=1
  ```
    Pseudo-steps:
    - init `low=mid=0`, `high=n-1`
    - while `mid <= high`:
        - if `arr[mid]==0`: swap with `low`; `low++`, `mid++`
        - elif `arr[mid]==1`: `mid++`
        - else (`2`): swap with `high`; `high--` (recheck new `arr[mid]`)
