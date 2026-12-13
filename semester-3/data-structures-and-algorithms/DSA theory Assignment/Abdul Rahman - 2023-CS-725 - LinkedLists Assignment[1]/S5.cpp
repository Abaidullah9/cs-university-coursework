#include <fstream>
#include <iostream>
#include <sstream>
#include <string>

using namespace std;

// Utility class to handle input validation and getting choices from the user
class Utility {
public:
    // static method to get int from the user with input validation
    static int get_int() {
        string s = get_string();
        for (char c : s)
            if (!isdigit(c))
                throw "Invalid input";
        return stoi(s);
    }
    // static method to get float from the user with input validation
    static float get_float() {
        string s = get_string();
        bool point = false;
        for (char c : s)
            if (c == '.' && !point)
                point = true;
            else if (!isdigit(c))
                throw "Invalid input";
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
        for (int i = 0; i < n; i++)
            cout << i + 1 << ". " << choices[i] << endl;
        int choice = get_int();
        if (choice < 1 || choice > n)
            throw "Invalid choice";
        return choice;
    }
};

class Product {
public:
    int id;
    string name;
    float price;
    int quantity;

    Product() : id(-1), name(""), price(-1), quantity(-1) {}
    Product(int id, string name, float price, int quantity) : id(id), name(name), price(price), quantity(quantity) {}

    void display() {
        cout << "Product(id=" << id << ", name=\"" << name << "\", price=" << price << ", quantity=" << quantity << ")" << endl;
    }

    // overloaded operator to read the product from a file
    friend stringstream& operator>>(stringstream& ss, Product& product) {
        string id, name, price, quantity;
        getline(ss, id, ',');
        getline(ss, name, ',');
        getline(ss, price, ',');
        getline(ss, quantity, ',');
        product.id = stoi(id);
        product.name = name;
        product.price = stof(price);
        product.quantity = stoi(quantity);
        return ss;
    }

    // overloaded operator to write the product to a file
    friend ofstream& operator<<(ofstream& out, Product& product) {
        out << product.id << "," << product.name << "," << product.price << "," << product.quantity << endl;
        return out;
    }
};

class Node {
public:
    Product data;
    Node* next;

    Node(Product data) : data(data), next(nullptr) {}
};

class SinglyLinkedList {
public:
    Node* head;

public:
    SinglyLinkedList() : head(nullptr) {}

    void addToTail(Product data) {
        Node* newNode = new Node(data);
        if (!head)
            head = newNode;
        else {
            Node* temp = head;
            while (temp->next)
                temp = temp->next;
            temp->next = newNode;
        }
    }

    void display() {
        if (!head)
            throw "List is empty";
        Node* temp = head;
        while (temp) {
            temp->data.display();
            temp = temp->next;
        }
    }

    // method to search and remove a node from the list
    // as searching and removing require traversing the list which if used separately will be inefficient, so combined them
    void searchByIdAndRemove(int id) {
        Node* temp = head;
        Node* prev = nullptr;
        while (temp) {
            if (temp->data.id == id) {
                if (prev)
                    prev->next = temp->next;
                else
                    head = temp->next;
                delete temp;
                return;
            }
            prev = temp;
            temp = temp->next;
        }
    }

    // Methods to search for a node by title and id

    Node* searchByTitle(string title) {
        Node* temp = head;
        while (temp) {
            if (temp->data.name == title)
                return temp;
            temp = temp->next;
        }
        return nullptr;
    }

    Node* searchById(int id) {
        Node* temp = head;
        while (temp) {
            if (temp->data.id == id)
                return temp;
            temp = temp->next;
        }
        return nullptr;
    }
};

// Manager class to manage the products and cart
class Manager {
public:
    SinglyLinkedList products;
    SinglyLinkedList cart;

public:
    // Constructor to load the products and cart from the file
    Manager() {
        loadProductsFromFile("products.csv");
        loadProductsFromFile("cart.csv");
    }

    // Destructor to save the products and cart to the file
    ~Manager() {
        saveProductsToFile("products.csv");
        saveProductsToFile("cart.csv");
    }

    // Method to load the products from a file
    void loadProductsFromFile(string filename) {
        ifstream file(filename);
        if (!file.is_open())
            throw "File not found";

        string line;
        while (getline(file, line)) {
            stringstream ss(line);
            Product product;
            ss >> product;
            products.addToTail(product);
        }
        file.close();
    }

    // Method to save the products to a file
    void saveProductsToFile(string filename) {
        ofstream file(filename);
        if (!file.is_open())
            throw "File not found";
        Node* temp = products.head;
        while (temp) {
            file << temp->data;
            temp = temp->next;
        }
        file.close();
    }

    // Methods to add and remove products from the cart

    // method to add a product to the cart
    // - it will decrease the quantity of the product in the products list
    // - if the product is already in the cart, it will increase the quantity
    void addToCart(int id) {
        Node* productsNode = products.searchById(id);
        if (!productsNode)
            throw "Product not found";
        if (productsNode->data.quantity == 0)
            throw "Product out of stock";

        productsNode->data.quantity--;
        Node* cartNode = cart.searchById(id);
        if (cartNode)
            cartNode->data.quantity++;
        else {
            Product p = productsNode->data;
            p.quantity = 1;
            cart.addToTail(p);
        }
    }

    // method to remove a product from the cart
    // - it will increase the quantity of the product in the products list
    // - if the quantity of the product in the cart is 1, it will remove the product from the cart
    void removeFromCart(int id) {
        Node* cartNode = cart.searchById(id);
        if (!cartNode)
            throw "Product not found";
        cartNode->data.quantity--;
        if (cartNode->data.quantity == 0)
            cart.searchByIdAndRemove(id);
        Node* productsNode = products.searchById(id);
        productsNode->data.quantity++;
    }

    // method to calculate the total price of the products in the cart
    float calculateTotal() {
        float total = 0;
        Node* temp = cart.head;
        while (temp) {
            total += temp->data.price * temp->data.quantity;
            temp = temp->next;
        }
        return total;
    }

    // Methods to display the products and cart

    void displayByTitle(string title) {
        Node* temp = products.searchByTitle(title);
        if (!temp)
            throw "Product not found";
        temp->data.display();
    }

    void displayById(int id) {
        Node* temp = products.searchById(id);
        if (!temp)
            throw "Product not found";
        temp->data.display();
    }
};

int main() {
    try {
        Manager m;
        string choices[] = {
            "View products",
            "View cart",
            "Search product by title",
            "Search product by id",
            "Add to cart",
            "Remove from cart",
            "Exit",
        };
        while (true) {
            system("cls");
            try {

                // Displaying the menu and getting the user choice
                int choice = Utility::get_choice(choices, 7);
                system("cls");
                cout << choices[choice - 1] << endl;

                switch (choice) {
                case 1:
                    m.products.display();
                    break;
                case 2:
                    m.cart.display();
                    break;
                case 3:
                    m.products.display();
                    cout << "Enter product title: ";
                    m.displayByTitle(Utility::get_string());
                    break;
                case 4:
                    m.products.display();
                    cout << "Enter product id: ";
                    m.displayById(Utility::get_int());
                    break;
                case 5:
                    m.products.display();
                    cout << "Enter product id: ";
                    m.addToCart(Utility::get_int());
                    cout << "Product added to cart" << endl;
                    break;
                case 6:
                    m.cart.display();
                    cout << "Enter product id: ";
                    m.removeFromCart(Utility::get_int());
                    cout << "Product removed from cart" << endl;
                    break;
                case 7:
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
