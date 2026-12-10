class TimeMap:

    def __init__(self):
        self.hashMap = collections.defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashMap[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashMap:
            return ""
        values = self.hashMap.get(key)
        if timestamp < values[0][1]:
            return ""
        l, r = 0, len(values) - 1

        while l <= r:
            m = (r + l) // 2
            if values[m][1] > timestamp:
                r = m - 1
            elif values[m][1] < timestamp:
                l = m + 1
            elif values[m][1] == timestamp:
                return values[m][0]
        
        return values[r][0]