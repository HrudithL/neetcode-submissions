class TimeMap:

    def __init__(self):
        self.mapping = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.mapping: 
            self.mapping[key].append(value)
        else:
            self.mapping[key] = [value]

    def get(self, key: str, timestamp: int) -> str:
        # if amount of timestamps recorded is less than current timestamp get, timestamp doesnt exist
        if len(self.mapping[key]) < timestamp - 1:
            return self.mapping[key][-1]
        return self.mapping[key][timestamp - 1]
