#include <iostream>
#include <string>

using namespace std;

// Utility class to handle input validation and getting choices from the user
class Utility {
public:
    // static method to get int from the user with input validation
    static int get_int() {
        string s = get_string();
        for (char c : s) {
            if (!isdigit(c)) {
                throw "Invalid input";
            }
        }
        return stoi(s);
    }
    // static method to get float from the user with input validation
    static float get_float() {
        string s = get_string();
        bool point = false;
        for (char c : s) {
            if (c == '.' && !point) {
                point = true;
            } else if (!isdigit(c)) {
                throw "Invalid input";
            }
        }
        return stof(s);
    }
    // static method to get string from the user
    static string get_string() {
        string s;
        getline(cin, s);
        if (s.empty())
            throw "Invalid input";
        return s;
    }

public:
    // static method to get choice from the user
    static int get_choice(string choices[], int n) {
        for (int i = 0; i < n; i++) {
            cout << i + 1 << ". " << choices[i] << endl;
        }
        int choice = get_int();
        if (choice < 1 || choice > n) {
            throw "Invalid choice";
        }
        return choice;
    }
};

template <class T>
class Node {
public:
    T* data;
    Node<T>* next;
    Node<T>* prev;

    Node(T* item) : data(item), next(nullptr), prev(nullptr) {}
};

template <class T>
class DoublyLinkedList {
private:
    Node<T>* head;
    Node<T>* tail;

public:
    DoublyLinkedList() : head(nullptr), tail(nullptr) {}

    void addToTail(T* item) {
        Node<T>* newNode = new Node<T>(item);
        if (!head) {
            head = tail = newNode;
        } else {
            tail->next = newNode;
            newNode->prev = tail;
            tail = newNode;
        }
    }

    void display() {
        if (!head) {
            throw "List is empty";
        }
        Node<T>* temp = head;
        while (temp) {
            temp->data->display();
            temp = temp->next;
        }
    }
    T* searchByTitle(string name) {
        Node<T>* temp = head;
        while (temp) {
            if (temp->data->name == name) {
                return temp->data;
            }
            temp = temp->next;
        }
        return nullptr;
    }
};

class Item {
public:
    bool isDirectory;
    string name;
    DoublyLinkedList<Item>* children;
    Item* parent;

    Item() : isDirectory(false), name(""), children(nullptr), parent(nullptr) {}

    // Constructor to initialize the item
    Item(bool isDirectory, string name, Item* parent) {
        this->isDirectory = isDirectory;
        this->name = name;
        this->parent = parent;
        if (isDirectory) {
            this->children = new DoublyLinkedList<Item>();
        } else {
            this->children = nullptr;
        }
    }

    void display() {
        cout << (isDirectory ? "[Directory] " : "[File] ") << name << endl;
    }

    // Function to display the current path
    static void printPath(Item* current) {
        if (current == nullptr)
            return;
        if (current->parent) {
            printPath(current->parent);
        }
        cout << current->name << " > ";
    }
};

// FileSystem class to manage the file system
// It contains the pointer to the root directory and the current directory
class FileSystem {
public:
    Item* root;
    Item* current;

    // Constructor to initialize the file system with root directory
    FileSystem() {
        root = new Item(true, "root", nullptr);
        current = root;
    }

    // Methods to navigate the file system

    void navigateToDirectory(string dirName) {
        if (!current->isDirectory)
            throw "Cannot navigate, not a directory.";

        Item* selected = current->children->searchByTitle(dirName);
        if (selected == nullptr || !selected->isDirectory)
            throw "Invalid directory.";

        current = selected;
    }

    void navigateUp() {
        if (current->parent == nullptr) {
            throw "Already at root.";
        }
        current = current->parent;
    }

    // Method to add item to the current directory
    void addItem(string name, bool isDirectory) {
        if (current->children->searchByTitle(name) != nullptr)
            throw "Item already exists.";
        current->children->addToTail(new Item(isDirectory, name, current));
    }

    // Method to display the current path and items
    void displayCurrent() {
        cout << "Current path: ";
        Item::printPath(current);
        cout << endl;
        cout << endl;
        cout << "Items: " << endl;
        try {
            current->children->display();
        } catch (const char* e) {
            cout << "No items to display." << endl;
        }
        cout << endl;
    }
};

int main() {
    try {
        FileSystem fs;
        string choices[] = {
            "Navigate to directory",
            "Navigate up",
            "Make directory",
            "Make file",
            "Exit",
        };
        while (true) {
            system("cls");
            try {
                // Display the current path and items
                fs.displayCurrent();

                // Displaying the menu and getting the user choice
                int choice = Utility::get_choice(choices, 5);
                system("cls");

                cout << choices[choice - 1] << endl;

                switch (choice) {
                case 1:
                    cout << "Enter directory name: ";
                    fs.navigateToDirectory(Utility::get_string());
                    cout << "Navigated to directory." << endl;
                    break;
                case 2:
                    fs.navigateUp();
                    cout << "Navigated up." << endl;
                    break;
                case 3:
                    cout << "Enter directory name: ";
                    fs.addItem(Utility::get_string(), true);
                    cout << "Directory created." << endl;
                    break;
                case 4:
                    cout << "Enter file name: ";
                    fs.addItem(Utility::get_string(), false);
                    cout << "File created." << endl;
                    break;
                case 5:
                    return 0;
                default:
                    throw "Invalid choice";
                }
            } catch (const char* e) {
                cout << e << endl;
            }
            system("pause");
        }
    } catch (const char* e) {
        cout << e << endl;
    }
    return 0;
}
