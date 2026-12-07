class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # empty heap array and heapify it
        
        # iterate thru nums
            # add num to heap
            # check if length exceed k
                # heappop
        
        # return 1st pop

        heap = []
        heapq.heapify(heap)

        for num in nums:
            heapq.heappush(heap,num)
        
            if len(heap) > k:
                heapq.heappop(heap)
    
        return heapq.heappop(heap)