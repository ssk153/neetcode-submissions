class MyHashSet:

    def __init__(self):
        self.nums = []
        
    def add(self, key: int) -> None:
        if key not in self.nums:
            self.nums.append(key)

    def remove(self, key: int) -> None:
        self.nums = [x for x in self.nums if x != key]

    def contains(self, key: int) -> bool:
        return key in self.nums


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)