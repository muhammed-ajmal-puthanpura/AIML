class HashTable:
    def __init__(self):
        self.Max=100
        self.arr=[None for i in range(self.Max)]
    
    def gethash(self,key):
        h=0
        for char in key:
            h+=ord(char)
        return h%self.Max
    
    def __setitem__(self,key,val):
        h=self.gethash(key)
        self.arr[h]=val 

    def __getitem__(self,key):
        h=self.gethash(key)
        return self.arr[h]
    
    def __delitem__(self,key):
        h=self.gethash(key)
        self.arr[h]=None
    
t=HashTable()
t["march 6"]=130
t["march 7"]=20

print(t.arr)
print(t["march 6"])
print(t["march 7"])
del t["march 6"]
print(t.arr)
print(t["march 6"])