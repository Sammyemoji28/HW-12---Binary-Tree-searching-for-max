
class Node():
    def __init__(self, val):
        self.value = val
        self.leftC = None
        self.rightC = None
        self.leftC_Max = None
        self.rightC_Max = None
    def insert(self, root, val):
        if root == None:
            return Node(val)
        if val < root.value:
            root.leftC = self.insert(root.leftC, val)
        else:
            root.rightC = self.insert(root.rightC, val)
        return root
    
    def inorder(self, node):
        if node:
            self.inorder(node.leftC)
            print(f"This root value is {node.value}")
            self.inorder(node.rightC)

    def findMax(self, node):
        if node:
            leftMax = self.findMax(node.leftC)
            rightMax = self.findMax(node.rightC)
            finalVal = max(node.value, leftMax, rightMax)
            
            return finalVal
        else:
            return -1
        
root = Node(19)
root.insert(root, 25)
root.insert(root, 12)
root.insert(root, 23)
root.insert(root, 21)
root.inorder(root)
maxVal = root.findMax(root)
print(f"The highest value in this tree is {maxVal}!")