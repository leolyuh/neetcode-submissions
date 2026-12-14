class TimeMap:

    def __init__(self):
        self.store = {} 

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []

        self.store[key].append([value, timestamp]) 
        
    def get(self, key: str, timestamp: int) -> str:
        res = ""
        values = self.store.get(key,[])

        l, r = 0, len(values) - 1

        while l <= r:
            m = (l + r) // 2
            #check middle
            if values[m][1] == timestamp:
                return values[m][0]
            #moving left
            elif values[m][1] < timestamp:
                res = values[m][0]
                l = m + 1

            else:
                r = m - 1

        return res
                    


        # we want the get function to give us the first value of the list
        # if there is no value, binary search to look for one
        
        
