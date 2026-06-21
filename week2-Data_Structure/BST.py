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
    
    def preorder(self):
        elements=[]
        #root
        elements.append(self.value)
        #left subtree
        if self.left:
            elements+=self.left.preorder()
        #right subtree
        if self.right:
            elements+=self.right.preorder()
        return elements
    
    def postorder(self):
        elements=[]

        #left subtree
        if self.left:
            elements+=self.left.postorder()
        #right subtree
        if self.right:
            elements+=self.right.postorder()
         #root
        elements.append(self.value)
        return elements
    
    def search(self,value):
        if self.value==value:
            return True
        if value<self.value:
            if self.left:
                return self.left.search(value)
            else:
                return False
        if value>self.value:
            if self.right:
                return self.right.search(value)
            else:
                return False
            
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
        
    def sum(self):
        total=0
        if self.left:
            total+=self.left.sum()
        total+=self.value
        if self.right:
            total+=self.right.sum()
        return total

    
def build_tree(elements):
    root=Bst(elements[0])
    for i in range(1,len(elements)):
        root.insert(elements[i])
    return root
        
numbers=[15,12,7,14,27,20,88,23]
root=build_tree(numbers)
print(root.inorder())
print(root.preorder())
print(root.postorder())
print(root.search(30))
print(root.find_min())
print(root.find_max())
print(root.sum())