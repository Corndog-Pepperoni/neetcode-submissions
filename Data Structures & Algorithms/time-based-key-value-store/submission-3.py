class TimeMap:

    def __init__(self):
        self.keyStore = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.keyStore[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        # Get the vals stored at the requested key
        values = self.keyStore[key]
        # If there is no vals or the only val in the key is more than timestamp
        # Each key is gauranteed to be sorted by timestamp, so if the first val for the key has a timestamp
        # more than the requested timestamp, then every other val for that key has a timestamp more than
        # the requested timestamp
        if not values or values[0][1] > timestamp:
            return ""

        l, r = 0, len(values) - 1

        while l <= r:
            m = (l + r) // 2

            # We want to return vals that are either at timestamp itself or at a timestamp closest to the
            # requested timestamp that is less than the requested timestamp
            if timestamp >= values[m][1]:
                nearest = values[m][0]
                l = m + 1
            # timestamp < values[m][1]
            else:
                r = m - 1
        
        return nearest
