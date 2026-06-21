class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []
        self.parent = None

    def get_level(self):
        level = 0
        p = self.parent
        while p:
            level += 1
            p = p.parent

        return level

    def print_tree(self, level):
        if self.get_level() <= level:
            spaces = ' ' * self.get_level() * 3
            prefix = spaces + "|__" if self.parent else ""
            print(prefix + self.data)
        if self.children:
            for child in self.children:
                child.print_tree(level)

    def add_child(self, child):
        child.parent = self
        self.children.append(child)

def build_location_tree():
    root = TreeNode("Global")

    india = TreeNode("india")
    gujarat = TreeNode("gujarat")
    karnataka = TreeNode("karnataka")
    india.add_child(gujarat)
    india.add_child(karnataka)
    gujarat.add_child(TreeNode("Ahmedabad"))
    gujarat.add_child(TreeNode("Baroda"))
    karnataka.add_child(TreeNode("Banglore"))
    karnataka.add_child(TreeNode("Mysore"))


    usa = TreeNode("usa")
    new_jersey = TreeNode("new jersey")
    california = TreeNode("california")
    usa.add_child(new_jersey)
    usa.add_child(california)
    new_jersey.add_child(TreeNode("princeton"))
    new_jersey.add_child(TreeNode("trenton"))
    california.add_child(TreeNode("san francisco"))
    california.add_child(TreeNode("mountain view")) 
    california.add_child(TreeNode("palo alto"))



    root.add_child(india)
    root.add_child(usa)

    root.print_tree(0)
    print("\n")
    root.print_tree(1)
    print("\n")
    root.print_tree(2)
    print("\n")
    root.print_tree(3)      
    print("\n")
    root.print_tree(4)

if __name__ == '__main__':
    build_location_tree()