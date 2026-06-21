class HashTable:
    def __init__(self):
        self.Max=10
        self.arr=[[] for i in range(self.Max)]
    
    def gethash(self,key):
        h=0
        for char in key:
            h+=ord(char)
        return h%self.Max
    
    def __setitem__(self,key,val):
        h=self.gethash(key)
        found=False
        for idx, element in enumerate(self.arr[h]):
            if element[0]==key:
                self.arr[h][idx]=(key,val)
                found=True
                break
        if not found:
            self.arr[h].append((key,val))

    def __getitem__(self,key):
        h=self.gethash(key)
        for element in self.arr[h]:
            if element[0]==key:
                return element[1]
        raise KeyError("Key not found")
    
    def __delitem__(self,key):
        h=self.gethash(key)
        for idx, element in enumerate(self.arr[h]):
            if element[0]==key:
                del self.arr[h][idx]
                return
        raise KeyError("Key not found")
    
t=HashTable()
t["march 6"]=130
t["march 7"]=20
t["march 6"]=150
print(t.arr)
print(t["march 6"])
t["march 17"]=170
print(t.arr)
print(t["march 17"])
del t["march 6"]
print(t.arr)
print(t["march 6"])

