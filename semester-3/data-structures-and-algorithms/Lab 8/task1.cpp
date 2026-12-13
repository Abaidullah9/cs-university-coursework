#include <iostream>
using namespace std;

class Node {
public:
    int data;
    Node* left;
    Node* right;
    Node(int data) : data(data), left(NULL), right(NULL) {}
};

class BST {
public:
    Node* root;
    BST() : root(NULL) {}

    void insert(int data) {
        root = insert(root, data);
    }

    Node* insert(Node* root, int data) {
        if (root == NULL)
            root = new Node(data);
        else if (data <= root->data)
            root->left = insert(root->left, data);
        else
            root->right = insert(root->right, data);
        return root;
    }

    void inorder() {
        inorder(root);
    }

    void inorder(Node* root) {
        if (root == NULL)
            return;
        inorder(root->left);
        cout << root->data << " ";
        inorder(root->right);
    }

    void preorder() {
        preorder(root);
    }

    void preorder(Node* root) {
        if (root == NULL)
            return;
        cout << root->data << " ";
        preorder(root->left);
        preorder(root->right);
    }

    void postorder() {
        postorder(root);
    }

    void postorder(Node* root) {
        if (root == NULL)
            return;
        postorder(root->left);
        postorder(root->right);
        cout << root->data << " ";
    }

    Node* search(int data) {
        return search(root, data);
    }

    Node* search(Node* root, int data) {
        if (root == NULL || root->data == data)
            return root;
        if (data < root->data)
            return search(root->left, data);
        return search(root->right, data);
    }

    Node* findMin(Node* root) {
        if (root == NULL)
            return NULL;
        while (root->left != NULL)
            root = root->left;
        return root;
    }

    Node* findMax(Node* root) {
        if (root == NULL)
            return NULL;
        while (root->right != NULL)
            root = root->right;
        return root;
    }

    void remove(int data) {
        root = remove(root, data);
    }

    Node* remove(Node* root, int data) {
        if (root == NULL)
            return root;
        if (data < root->data)
            root->left = remove(root->left, data);
        else if (data > root->data)
            root->right = remove(root->right, data);
        else {
            if (root->left == NULL) {
                Node* temp = root->right;
                delete root;
                return temp;
            }
            else if (root->right == NULL) {
                Node* temp = root->left;
                delete root;
                return temp;
            }
            Node* temp = findMin(root->right);
            root->data = temp->data;
            root->right = remove(root->right, temp->data);
        }
        return root;
    }

    int findClosest(int target) {
        return findClosest(root, target, INT_MAX);
    }

    int findClosest(Node* root, int target, int closest) {
        if (root == NULL)
            return closest;
        int currentDiff = (root->data - target < 0 ? -(root->data - target) : (root->data - target));
        int closestDiff = (closest - target < 0 ? -(closest - target) : (closest - target));
        if (root->data != target && currentDiff < closestDiff)
            closest = root->data;
        if (target < root->data)
            return findClosest(root->left, target, closest);
        else
            return findClosest(root->right, target, closest);
    }
};

int main() {
    BST bst;
    bst.insert(15);
    bst.insert(1);
    bst.insert(12);
    bst.insert(13);
    bst.insert(10);
    bst.insert(1);
    bst.insert(2);
    bst.insert(3);
    bst.insert(4);
    bst.insert(5);
    bst.insert(6);
    bst.insert(17);
    bst.insert(18);
    bst.insert(20);
    bst.insert(21);

    cout << "Inorder: ";
    bst.inorder();
    cout << endl;

    int target = 13;
    cout << "Closest to " << target << ": " << bst.findClosest(target) << endl;

    target = 0;
    cout << "Closest to " << target << ": " << bst.findClosest(target) << endl;

    target = 16;
    cout << "Closest to " << target << ": " << bst.findClosest(target) << endl;

    target = 15;
    cout << "Closest to " << target << ": " << bst.findClosest(target) << endl;

    // cout << "Is the tree balanced? " << (bst.isBalanced() ? "Yes" : "No") << endl;

    return 0;
}