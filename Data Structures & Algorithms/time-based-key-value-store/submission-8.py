class TimeMap:

    def __init__(self):
        self.name_map = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.name_map:
            self.name_map[key] = []
        fmt = (value, timestamp)
        self.name_map[key].append(fmt)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.name_map:
            return ""

        L,R = 0, len(self.name_map[key])-1
        val_arr = self.name_map[key]

        closest = [-1,math.inf]

        while L <= R:
            mid = (L+R)//2
            
            if val_arr[mid][1] == timestamp:
                return val_arr[mid][0]
            
            if val_arr[mid][1] < timestamp:
                L = mid + 1

                time_diff = timestamp - val_arr[mid][1]
                if time_diff < closest[1]:
                    closest[0] = mid
                    closest[1] = time_diff

            else:
                R = mid - 1
        
        if closest[0] == -1:
            return ""
            
        return val_arr[closest[0]][0]
