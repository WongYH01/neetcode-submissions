class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # init min heap
        # iterate thru nums
            # push elem inside heap
            # check if the length of heap exceeds k
                # pop from heap
        
        # return the pop

        min_heap = []
        heapq.heapify(min_heap)

        for num in nums:
            heapq.heappush(min_heap,num)
            if len(min_heap) > k:
                heapq.heappop(min_heap)
        
        return heapq.heappop(min_heap)