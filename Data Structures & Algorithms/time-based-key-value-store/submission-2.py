class TimeMap:

    def __init__(self):
        self.keyStore = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keyStore:
            self.keyStore[key] = []
        self.keyStore[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        values = self.keyStore.get(key, [])
        nearest = ""
        l, r = 0, len(values) - 1

        while l <= r:
            m = (l + r) // 2

            if timestamp >= values[m][1]:
                nearest = values[m][0]
                l = m + 1
            elif timestamp < values[m][1]:
                r = m - 1
        
        return nearest
