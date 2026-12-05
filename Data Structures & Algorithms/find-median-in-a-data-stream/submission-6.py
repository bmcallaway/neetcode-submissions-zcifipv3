class MedianFinder:
    #1 0 -1 -2
    #max: 0 1 2
    #min: 1 
    def __init__(self):
        self.min_heap, self.max_heap = [], []
        self.size = 0


    def addNum(self, num: int) -> None:
        self.size += 1
        if not self.min_heap and not self.max_heap:
            heapq.heappush(self.max_heap, num)
        elif self.max_heap and num < self.max_heap[0]:
            heapq.heappush(self.min_heap, -num)
        elif self.max_heap and num >= self.max_heap[0]:
            heapq.heappush(self.max_heap, num)
        if len(self.min_heap) - len(self.max_heap) > 1:
            val = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -val)
        elif len(self.max_heap) - len(self.min_heap) > 1:
            val = heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, -val)

    def findMedian(self) -> float:
        if self.size % 2 == 0:
            median = (-self.min_heap[0] + self.max_heap[0]) / 2
            return median
        else:
            if len(self.min_heap) > len(self.max_heap):
                return -self.min_heap[0]
            else:
                return self.max_heap[0]
        