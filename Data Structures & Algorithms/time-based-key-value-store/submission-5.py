class TimeMap:

    def __init__(self):
        self.mapping = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.mapping: 
            self.mapping[key].append((timestamp, value))
        else:
            self.mapping[key] = [(timestamp, value)]

    def get(self, key: str, timestamp: int) -> str:
        # binary search the array make sure to go right if unknown to get maximal 

        # thinking of bin search as a threshold for where the value has to be between, if its broken by exceeding on the right, then return current element, if broken on the left, return curr - 1 element

        if key not in self.mapping:
            return ''

        l = 0
        r = len(self.mapping[key]) - 1
        
        while True:

            mid = (l + r) // 2
            curr = self.mapping[key][mid]

            if curr[0] == timestamp:
                return curr[1]
            elif curr[0] < timestamp:
                # pull left up to mid
                l = mid + 1
                if l > r:
                    return curr[1]
                continue
            else:
                r = mid - 1
                if l > r:
                    if mid - 1 < 0:
                        return ''
                    return self.mapping[key][mid - 1][1]
                continue






        
        
