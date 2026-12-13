class Tree_Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    if root is None:
        return Tree_Node(key)
    else:
        if root.val < key:
            root.right = insert(root.right, key)
        else:
            root.left = insert(root.left, key)
    return root

def Build_Bst_From_Pre_order(pre_order):
    if not pre_order:
        return None
    root = Tree_Node(pre_order[0])
    for key in pre_order[1:]:
        insert(root, key)
    return root

def Print_Inorder(root):
    if root:
        Print_Inorder(root.left)
        print(root.val, end=' ')
        Print_Inorder(root.right)

def Print_Post_Order(root):
    if root:
        Print_Post_Order(root.left)
        Print_Post_Order(root.right)
        print(root.val, end=' ')

def main():
    pre_order = [10, 5, 1, 7, 40, 50]
    print("Pre_order Traversal:", pre_order)
    
    root = Build_Bst_From_Pre_order(pre_order)
    
    print("\nInorder Traversal : ")
    Print_Inorder(root)
    
    print("\nPostorder Traversal :")
    Print_Post_Order(root)

if __name__ == "__main__":
    main()