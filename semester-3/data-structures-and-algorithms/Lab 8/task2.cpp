#include <iostream>
using namespace std;

class Bnode
{
public:
    int key;
    Bnode *right;
    Bnode *left;

    Bnode(int key)
    {
        this->key = key;
        right = NULL;
        left = NULL;
    }
    ~Bnode() {}
};

class BST
{
public:
    Bnode *root;

    BST() : root(nullptr) {}

    void insert(Bnode *newnode)
    {
        if (root == nullptr)
        {
            root = newnode;
            return;
        }

        Bnode *rptr = root;
        Bnode *bptr = nullptr;

        while (rptr != nullptr)
        {
            bptr = rptr;
            if (rptr->key > newnode->key)
            {
                rptr = rptr->left;
            }
            else if (rptr->key < newnode->key)
            {
                rptr = rptr->right;
            }
            else
            {
                return; // Avoid duplicate keys
            }
        }

        if (bptr->key > newnode->key)
        {
            bptr->left = newnode;
        }
        else
        {
            bptr->right = newnode;
        }
    }

    void in_order(Bnode *root)
    {
        if (root != NULL)
        {
            in_order(root->left);
            cout << root->key << " ";
            in_order(root->right);
        }
    }

    void pre_order(Bnode *root)
    {
        if (root != NULL)
        {
            cout << root->key << " ";
            pre_order(root->left);
            pre_order(root->right);
        }
    }

    void post_order(Bnode *root)
    {
        if (root != NULL)
        {
            post_order(root->left);
            post_order(root->right);
            cout << root->key << " ";
        }
    }

    Bnode *search(int value)
    {
        Bnode *current = root;
        while (current != NULL)
        {
            if (current->key == value)
            {
                return current;
            }
            if (current->key > value)
            {
                current = current->left;
            }
            else
            {
                current = current->right;
            }
        }
        return nullptr;
    }

    Bnode *find_min(Bnode *root)
    {
        if (root == nullptr)
        {
            cout << "Tree is empty" << endl;
            return nullptr;
        }
        while (root->left != nullptr)
        {
            root = root->left;
        }
        return root;
    }

    Bnode *find_max(Bnode *root)
    {
        if (root == nullptr)
        {
            cout << "Tree is empty" << endl;
            return nullptr;
        }
        while (root->right != nullptr)
        {
            root = root->right;
        }
        return root;
    }

    Bnode *delete_node(Bnode *root, int key)
    {
        if (!root)
        {
            return nullptr;
        }

        if (key < root->key)
        {
            root->left = delete_node(root->left, key);
        }
        else if (key > root->key)
        {
            root->right = delete_node(root->right, key);
        }
        else
        {
            if (!root->left && !root->right)
            {
                delete root;
                return nullptr;
            }
            if (!root->left)
            {
                Bnode *temp = root->right;
                delete root;
                return temp;
            }
            if (!root->right)
            {
                Bnode *temp = root->left;
                delete root;
                return temp;
            }

            Bnode *successor = find_min(root->right);
            root->key = successor->key;
            root->right = delete_node(root->right, successor->key);
        }

        return root;
    }
    Bnode *findTarget(Bnode *root, int target)
    {
        Bnode *current = root;
        while (current != nullptr)
        {
            if (current->key == target)
            {
                return current;
            }
            if (current->key > target)
            {
                current = current->left;
            }
            else
            {
                current = current->right;
            }
        }
        return nullptr;
    }

    Bnode *findPredecessor(Bnode *root)
    {
        if (root != nullptr)
        {
            Bnode *current = root->left;
            while (current && current->right != nullptr)
            {
                current = current->right;
            }
            return current;
        }
        else
            return nullptr;
    }

    Bnode *findSuccessor(Bnode *root)
    {
        if (root != nullptr)
        {
            Bnode *current = root->right;
            while (current && current->left != nullptr)
            {
                current = current->left;
            }
            return current;
        }
        else
            return nullptr;
    }

    Bnode *findClosestValue(Bnode *root, int target)
    {
        Bnode *targetNode = findTarget(root, target);
        if (targetNode == nullptr)
            return nullptr;

        Bnode *predecessor = findPredecessor(targetNode);
        Bnode *successor = findSuccessor(targetNode);

        if (targetNode->left == nullptr && targetNode->right == nullptr) // If the node is a leaf node
            return findPredecessor(targetNode);

        if (predecessor == nullptr)
            return successor;
        if (successor == nullptr)
            return predecessor;

        if (abs(predecessor->key - target) < abs(successor->key - target))
            return predecessor;
        else
            return successor;
    }

    void A()
    {
        cout << root->key << endl;
    }
    /* Bnode* find_min_b(int value) {
         Bnode* node = search(value);
         if (node) {
             return find_min(node);
         }
         return nullptr;
     }*/
    Bnode *find_min_below(int value)
    {
        Bnode *node = search(value);
        if (node == nullptr)
        {
            cout << "Value " << value << " not found in the tree." << endl;
            return nullptr;
        }
        cout << node->key;
    }
    // Calculate the height of the tree
    int height(Bnode *root)
    {
        if (root == NULL)
        {
            return 0;
        }
        else
        {
            int left_height = height(root->left);
            int right_height = height(root->right);
            return max(left_height, right_height) + 1;
        }
    }

    // Check if the tree is balanced
    bool is_balanced(Bnode *root)
    {
        if (root == NULL)
        {
            return true;
        }
        if(root->left == NULL && root->right == NULL)
        {
            return true;
        }
        int left_height = height(root->left);
        int right_height = height(root->right);

        if ((left_height - right_height == 1 || left_height - right_height == 0 || left_height - right_height == -1)&&is_balanced(root->left)&&is_balanced(root->right))
        {
            return true;
        }
        else
        {
            return false;
        }
    }
};

int main()
{
    BST b1;
    b1.insert(new Bnode(20));
    b1.insert(new Bnode(10));
    b1.insert(new Bnode(30));
    b1.insert(new Bnode(5));
    b1.insert(new Bnode(15));
    b1.insert(new Bnode(25));
    b1.insert(new Bnode(35));
    b1.insert(new Bnode(3));
    b1.insert(new Bnode(7));
    b1.insert(new Bnode(12));
    b1.is_balanced(b1.root) ? cout << "Balanced" : cout << "Not Balanced";
    // int value;
    // cout << "Enter Value to find min below: ";
    // cin >> value;
    // Bnode *min_below = b1.find_min_below(value);
    // if (min_below)
    // {
    //     cout << "Minimum value below node " << value << ": " << min_below->key << endl;
    // }
    // else
    // {
    //     cout << "No subtree for value " << value << " or value not found." << endl;
    // }
    // Bnode *mi = b1.find_min(b1.root->right);
    // cout << "Smallest value in BST: " << (mi ? mi->key : -1) << endl;

    // mi = b1.find_min(b1.root->left);
    // cout << "Smallest value in BST: " << (mi ? mi->key : -1) << endl;

    // cout << "Pre-order Traversal:" << endl;
    // b1.pre_order(b1.root);
    // cout << endl;

    // cout << "Post-order Traversal:" << endl;
    // b1.post_order(b1.root);
    // cout << endl;

    // cout << "Deleting node with key 2:" << endl;
    // b1.root = b1.delete_node(b1.root, 2);
    // b1.in_order(b1.root);
    // cout << endl;

    // cout << "Deleting node with key 20:" << endl;
    // b1.root = b1.delete_node(b1.root, 20);
    // b1.in_order(b1.root);
    // cout << endl;

    // if (b1.search(20))
    // {
    //     cout << "Node with value 20 is found" << endl;
    // }
    // else
    // {
    //     cout << "Node with value 20 is not found" << endl;
    // }
    // /*if (!b1.find_min(b1.root)) {
    //     cout << (b1.find_min(b1.root))->key;
    //     cout << endl;
    // }
    // else {
    //     cout << "empty" << endl;
    // }*/
    // Bnode *min = b1.find_min(b1.root);
    // cout << "Smallest value in BST: " << (min ? min->key : -1) << endl;

    // Bnode *max = b1.find_max(b1.root);
    // cout << "Largest value in BST: " << (max ? max->key : -1) << endl;
    // b1.A();
    // return 0;
}
