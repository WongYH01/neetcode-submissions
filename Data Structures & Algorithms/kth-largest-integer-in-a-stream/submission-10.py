class KthLargest:
    # helper function to push (percolate up) taking heap array and val as param 
        # append the val to the array
        # while the parent elem is bigger than the target elem
            # tmp to store parent
            # swap parent with target
            # target with tmp
            # set index to be parent now
    def push (self, val):
        self.heap.append(val)
        idx = len(self.heap)-1

        while self.heap[idx//2] > self.heap[idx] and idx > 1:
            tmp = self.heap[idx//2]
            self.heap[idx//2] = self.heap[idx] 
            self.heap[idx] = tmp
            idx = idx//2

    # helper function to pop (percolate down) taking heap array as param
        # change the elem of index 1 to the last index elem
        
        # while the next left index does not exceed length of arr
            # (SWAP RIGHT CONDITION): right index does not exceed length & right index elem bigger than curr elem & right index bigger than left index elem
                # tmp to store right
                # change curr to right
                # change right to tmp
                # move the index to right

            # (SWAP LEFT CONDITION): left index elem more than curr index elem
                # tmp to store left
                # change curr to left
                # change left to tmp
                # move the index to left
            # else
                # leave loop 
    def pop(self):
        heap = self.heap
        heap[1] = heap.pop()
        curr_idx = 1

        while curr_idx * 2 < len(heap):
            if (curr_idx*2+1 < len(heap)) and (heap[curr_idx*2+1] < heap[curr_idx*2]) and (heap[curr_idx*2+1] < heap[curr_idx]):
                tmp = heap[curr_idx*2+1]
                heap[curr_idx*2+1] = heap[curr_idx]
                heap[curr_idx] = tmp
                curr_idx = curr_idx*2+1
            
            elif (heap[curr_idx*2] < heap[curr_idx]):
                tmp = heap[curr_idx*2]
                heap[curr_idx*2] = heap[curr_idx]
                heap[curr_idx] = tmp
                curr_idx = curr_idx*2

            else:
                break

    def __init__(self, k: int, nums: List[int]):
        # init the heap with [1]
        self.heap = [0]
        self.cap = k

        for num in nums:
            self.push(num)

    def add(self, val: int) -> int:
        # use push helper to put val into heap
        # check if length of heap exceeds cap
            # use pop helper
        # return index 1 of heap
        self.push(val)
        while len(self.heap)-1 > self.cap:
            self.pop()
        return self.heap[1]
