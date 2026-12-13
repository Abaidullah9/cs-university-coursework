#include <iostream>
using namespace std;

class Node
{
public:
    int data;
    Node *left_child;
    Node *right_child;

    Node(int data)
    {
        this->data = data;
        right_child = nullptr;
        left_child = nullptr;
    }
};

class BST
{
private:
    Node *root;

public:
    BST()
    {
        root = nullptr;
    }

    void insert(int data)
    {
        Node *newnode = new Node(data);
        if (root == nullptr)
        {
            root = newnode;
            return;
        }
        Node *current = root;
        Node *parent = nullptr;

        while (current != nullptr)
        {
            parent = current;
            if (data < current->data)
            {
                current = current->left_child;
            }
            else if (data > current->data)
            {
                current = current->right_child;
            }
            else
            {
                delete newnode;
                return;
            }
        }

        if (data < parent->data)
        {
            parent->left_child = newnode;
        }
        else
        {
            parent->right_child = newnode;
        }
    }

    bool search(int data)
    {
        Node *current = root;
        while (current != nullptr)
        {
            if (data == current->data)
            {
                return true;
            }
            else if (data < current->data)
            {
                current = current->left_child;
            }
            else
            {
                current = current->right_child;
            }
        }
        return false;
    }

    void recursive_inorder_traversal(Node *r)
    {
        if (r != nullptr)
        {
            recursive_inorder_traversal(r->left_child);
            cout << r->data << " ";
            recursive_inorder_traversal(r->right_child);
        }
    }

    void recursive_post_order_traversal(Node *r)
    {
        if (r != nullptr)
        {
            recursive_post_order_traversal(r->left_child);
            recursive_post_order_traversal(r->right_child);
            cout << r->data << " ";
        }
    }

    void recursive_pre_order_traversal(Node *r)
    {
        if (r != nullptr)
        {
            cout << r->data << " ";
            recursive_pre_order_traversal(r->left_child);
            recursive_pre_order_traversal(r->right_child);
        }
    }
    void inorderTraversal()
    {
        recursive_inorder_traversal(root);
        cout << endl;
    }
    void postorderTraversal()
    {
        recursive_post_order_traversal(root);
        cout << endl;
    }
    void preorderTraversal()
    {
        recursive_pre_order_traversal(root);
        cout << endl;
    }
    
};

int main()
{
    BST t1;
    t1.insert(10);
    t1.insert(11);
    t1.insert(9);
    t1.insert(7);
    t1.insert(8);
    t1.insert(6);
    t1.insert(5);
    t1.insert(1);
    t1.insert(12);
    t1.insert(13);
    t1.insert(15);

    t1.insert(16);
    cout << "Inorder Traversal: ";
    t1.inorderTraversal();
    cout << "Post-order Traversal: ";
    t1.postorderTraversal();
    cout << "Preorder Traversal: ";
    t1.preorderTraversal();
    cout << "Search for 7: " << (t1.search(7) ? "Found" : "Not Found") << endl;
    cout << "Search for 13: " << (t1.search(13) ? "Found" : "Not Found") << endl;

    return 0;
}
