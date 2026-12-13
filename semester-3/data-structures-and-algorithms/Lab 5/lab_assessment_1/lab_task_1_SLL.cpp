#include <iostream>
#include <string>
using namespace std;

// Class to represent a node for each bank account
class AccountNode
{
public:
    int Account_no;       
    string customer_Name; 
    string account_type;  
    double balance;      
    AccountNode *nextptr; 
    // Constructor to initialize account details
    AccountNode(int Account_no, string customer_Name, string account_type, double balance)
    {
        this->Account_no = Account_no;
        this->account_type = account_type;
        this->balance = balance;
        this->customer_Name = customer_Name;
        nextptr = NULL; // Initialize the next pointer to NULL
    }
};

// Class to represent the bank and manage account operations
class Bank
{
private:
    AccountNode *headptr; // Pointer to the head node of the linked list of accounts

public:
    // Constructor to initialize the head pointer to NULL (empty list)
    Bank()
    {
        headptr = NULL;
    }

    // Function to display details of all accounts in the list
    void display_all_accounts()
    {
        if (isEmpty()) // Check if the list is empty
        {
            cout << "No accounts to display." << endl;
            return;
        }

        // Traverse through the list and display each account
        AccountNode *temp = headptr;
        while (temp != nullptr)
        {
            display_account_details(temp);
            temp = temp->nextptr;
        }
    }

    // Function to display the details of a single account
    void display_account_details(AccountNode *account)
    {
        cout << "Account No : " << account->Account_no << " Customer Name : " << account->customer_Name
             << " Account Type : " << account->account_type << " Balance : " << account->balance << " " << endl;
    }

    // Function to check if the account list is empty
    bool isEmpty()
    {
        if (headptr == NULL) // Check if the head pointer is NULL
        {
            cout << "List Is Empty : " << endl;
            return true;
        }
        else
            return false;
    }

    // Function to create a new account and add it to the list
    void create_Account(AccountNode *newnode)
    {
        if (!isEmpty()) // If the list is not empty, append the new node at the end
        {
            AccountNode *temp = headptr;
            while (temp->nextptr != NULL)
            {
                if (temp->Account_no == newnode->Account_no)
                {
                    cout << "Account Alreay Exists : " << endl;
                    return;
                }
                temp = temp->nextptr;
            }
            temp->nextptr = newnode;
        }
        else // If the list is empty, set the new node as the head node
        {
            headptr = newnode;
        }
    }

    // Function to close (delete) an account by account number
    void close_Account(int Account_no)
    {
        if (isEmpty()) // If the list is empty, do nothing
        {
            return;
        }

        // If the head node has the account to be deleted
        if (headptr->Account_no == Account_no)
        {
            AccountNode *temp = headptr;
            headptr = headptr->nextptr; // Move head to the next node
            delete temp;                // Free the memory of the deleted node
            return;
        }

        // Traverse to find the node with the matching account number
        AccountNode *temp = headptr;
        while (temp->nextptr != nullptr && temp->nextptr->Account_no != Account_no)
        {
            temp = temp->nextptr;
        }

        if (temp->nextptr == nullptr) // Account not found
        {
            cout << "Account Not Found" << endl;
            return;
        }

        // Delete the matching account node
        AccountNode *_delete = temp->nextptr;
        temp->nextptr = temp->nextptr->nextptr;
        delete _delete;
    }

    // Function to update account information by account number
    void update_Account_Info(int Account_no, string customer_Name, string account_type, double balance)
    {
        AccountNode *temp = headptr;
        while (temp != nullptr)
        {
            if (temp->Account_no == Account_no) // If the account number matches, update details
            {
                temp->customer_Name = customer_Name;
                temp->account_type = account_type;
                temp->balance = balance;
                return;
            }
            temp = temp->nextptr;
        }
    }

    // Function to search for an account by account number and display its details
    void search_Account_by_no(int Account_no)
    {
        if (isEmpty())
        {
            cout << "The List of Account is Empty : " << endl;
        }
        AccountNode *temp = headptr;
        while (temp != nullptr)
        {
            if (temp->Account_no == Account_no) // If account found, display details
            {
                display_account_details(temp);
                return;
            }
            temp = temp->nextptr;
        }
        cout << "Account Not Found : " << endl;
    }

    // Function to search for an account by customer name and display its details
    void search_account_by_name(const string &customer_Name)
    {
        if (isEmpty())
        {
            cout << "The List of Account is Empty : " << endl;
        }
        AccountNode *temp = headptr;
        while (temp != nullptr)
        {
            if (temp->customer_Name == customer_Name) // If account found, display details
            {
                display_account_details(temp);
                return;
            }
            temp = temp->nextptr;
        }
        cout << "Account Not Found : " << endl;
    }

    // Helper function to swap two account nodes' data (used in sorting)
    void swap(AccountNode *a, AccountNode *b)
    {
        // Swap all attributes of the two nodes
        int tempAccNo = a->Account_no;
        a->Account_no = b->Account_no;
        b->Account_no = tempAccNo;

        string tempName = a->customer_Name;
        a->customer_Name = b->customer_Name;
        b->customer_Name = tempName;

        string tempType = a->account_type;
        a->account_type = b->account_type;
        b->account_type = tempType;

        double tempBalance = a->balance;
        a->balance = b->balance;
        b->balance = tempBalance;
    }

    // Function to sort the accounts by balance in descending order
    void sort_by_balance()
    {
        if (isEmpty() || headptr->nextptr == nullptr) // If list is empty or has only one node, no need to sort
        {
            return;
        }

        bool swapped;
        do
        {
            swapped = false;
            AccountNode *current = headptr;

            // Traverse the list and swap nodes if they are out of order
            while (current->nextptr != nullptr)
            {
                AccountNode *next = current->nextptr;
                if (current->balance < next->balance)
                {
                    swap(current, next); // Swap accounts if balance is in wrong order
                    swapped = true;
                }
                current = current->nextptr;
            }
        } while (swapped); // Repeat until no swaps are made (sorted)
    }

    // Function to display the menu options to the user
    void display_menu()
    {
        cout << "\n===== Bank Account Management System =====\n";
        cout << "1. Create Account\n";
        cout << "2. Close Account\n";
        cout << "3. Update Account Information\n";
        cout << "4. Search Account by Account Number\n";
        cout << "5. Search Account by Customer Name\n";
        cout << "6. Sort Accounts by Balance\n";
        cout << "7. Display All Accounts\n";
        cout << "8. Exit\n";
        cout << "=========================================\n";
        cout << "Enter your choice: ";
    }
};

int main()
{
    Bank bank;
    int choice;

    // Main loop to display menu and process user choices
    do
    {
        bank.display_menu();
        cin >> choice;
        switch (choice)
        {
        case 1:
        {
            // Create a new account
            int Account_no;
            string customer_Name, account_type;
            double balance;

            cout << "Enter Account No: ";
            cin >> Account_no;
            cin.ignore(); // Ignore newline character after integer input
            cout << "Enter Customer Name: ";
            getline(cin, customer_Name);
            cout << "Enter Account Type: ";
            getline(cin, account_type);
            cout << "Enter Balance: ";
            cin >> balance;

            AccountNode *newAccount = new AccountNode(Account_no, customer_Name, account_type, balance);
            bank.create_Account(newAccount);
            cout << "Account Created Successfully" << endl;
            break;
        }
        case 2:
        {
            // Close an account
            int Account_no;
            cout << "Enter Account No to Close: ";
            cin >> Account_no;
            bank.close_Account(Account_no);
            cout << "Account Closed Successfully" << endl;
            break;
        }
        case 3:
        {
            // Update account information
            int Account_no;
            string customer_Name, account_type;
            double balance;

            cout << "Enter Account No to Update: ";
            cin >> Account_no;
            cin.ignore();
            cout << "Enter New Customer Name: ";
            getline(cin, customer_Name);
            cout << "Enter New Account Type: ";
            getline(cin, account_type);
            cout << "Enter New Balance: ";
            cin >> balance;

            bank.update_Account_Info(Account_no, customer_Name, account_type, balance);
            cout << "Account Information Updated Successfully" << endl;
            break;
        }
        case 4:
        {
            // Search for an account by account number
            int Account_no;
            cout << "Enter Account No to Search: ";
            cin >> Account_no;
            bank.search_Account_by_no(Account_no);
            break;
        }
        case 5:
        {
            // Search for an account by customer name
            string customer_Name;
            cin.ignore();
            cout << "Enter Customer Name to Search: ";
            getline(cin, customer_Name);
            bank.search_account_by_name(customer_Name);
            break;
        }
        case 6:
        {
            // Sort accounts by balance and display
            bank.sort_by_balance();
            bank.display_all_accounts();
            cout << "Accounts Sorted by Balance in Descending Order" << endl;
            break;
        }
        case 7:
        {
            // Display all accounts
            bank.display_all_accounts();
            break;
        }
        case 8:
            cout << "Exiting..." << endl;
            break;
        default:
            cout << "Invalid Choice. Try Again." << endl;
        }
    } while (choice != 8); // Exit loop when choice is 8

    return 0;
}
