class Bst:
    def __init__(self,value):
        self.value=value
        self.left=None
        self.right=None

    def insert(self,value):
        if value == self.value:
            return  
        if value < self.value:
            if self.left:
                self.left.insert(value)
            else:
                self.left=Bst(value)
        else:
            if self.right:
                self.right.insert(value)
            else:
                self.right=Bst(value)
    
    def find_min(self):
        if self.left:
            return self.left.find_min()
        else:
            return self.value
        
    def find_max(self):
        if self.right:
            return self.right.find_max()
        else:
            return self.value
    
    def inorder(self):
        elements=[]
        #left subtree
        if self.left:
            elements+=self.left.inorder()
        #root
        elements.append(self.value)
        #right subtree
        if self.right:
            elements+=self.right.inorder()
        return elements
    
    def delete(self,value):
        if value<self.value:
            if self.left:
                self.left=self.left.delete(value)
        elif value>self.value:
            if self.right:
                self.right=self.right.delete(value)
        else:
            if self.left is None and self.right is None:
                return None
            if self.left is None:
                return self.right
            if self.right is None:
                return self.left
            
            '''min_val=self.right.find_min()
            self.value=min_val
            self.right=self.right.delete(min_val)'''

            max_val=self.left.find_max()
            self.value=max_val
            self.left=self.left.delete(max_val)
        return self 
    
def build_tree(elements):
    root=Bst(elements[0])
    for i in range(1,len(elements)):
        root.insert(elements[i])
    return root
    
numbers=[15,12,7,14,27,20,88,23]
root=build_tree(numbers)
print(root.inorder())
root.delete(12)
print(root.inorder())
