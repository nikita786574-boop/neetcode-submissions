class TimeMap:

    def __init__(self):
        self.key_value = dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.key_value[key] = self.key_value.get(key, []) + [(timestamp, value)]

    def get(self, key: str, timestamp: int) -> str:
        values = self.key_value.get(key, [])
        left = 0
        right = len(values) - 1
        if right == -1:
            return ''
        
        if right == 0:
            if values[0][0] <= timestamp:
                return values[0][1]
            else:
                return ''
        while left < right:
            med = (right - left)//2 + (right - left)%2 + left
            if values[med][0] <= timestamp:
                left = med
            if values[med][0] > timestamp:
                right = med - 1
        return values[left][1] if values[left][0] <= timestamp else ''
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)