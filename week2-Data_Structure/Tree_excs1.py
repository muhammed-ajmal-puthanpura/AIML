class TreeNode:
    def __init__(self, name,designation):
        self.name = name
        self.designation = designation
        self.children = []
        self.parent = None

    def get_level(self):
        level = 0
        p = self.parent
        while p:
            level += 1
            p = p.parent

        return level

    def print_tree(self,value):
        spaces = ' ' * self.get_level() * 3
        prefix = spaces + "|__" if self.parent else ""
        if value == "name":
            print(prefix + self.name)
        elif value == "designation":
            print(prefix + self.designation)
        elif value == "both":
            print(prefix + self.name + " (" + self.designation + ")")
        
        if self.children:
            for child in self.children:
                child.print_tree(value)

    def add_child(self, child):
        child.parent = self
        self.children.append(child)

def build_management_tree():
    root = TreeNode("Nilupul", "CEO")

    CTO = TreeNode("chinmay", "CTO")
    Infra = TreeNode("viswa", "Infrastructure Head")
    CTO.add_child(Infra)
    Infra.add_child(TreeNode("dhaval", "Cloud Manager"))
    Infra.add_child(TreeNode("abhijit", "App Manager"))
    CTO.add_child(TreeNode("Amir", "Application Head"))
    

    Hr_head = TreeNode("gels", "HR Head")
    Hr_head.add_child(TreeNode("peter", "Recruitment Manager"))
    Hr_head.add_child(TreeNode("waqas", "Policy Manager"))
   

    

    root.add_child(CTO)
    root.add_child(Hr_head)
    
    root.print_tree("name")
    print("\n")
    root.print_tree("designation")
    print("\n")
    root.print_tree("both")

if __name__ == '__main__':
    build_management_tree()