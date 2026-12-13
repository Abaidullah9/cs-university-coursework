#include<iostream>
using namespace std;
class AccountNode {
public:
	int Account_no;
	string customer_Name;
	string account_type;
	double balance;
	AccountNode* nextptr;
	AccountNode(int Account_no, string customer_Name, string account_type, double balance) {
		this->Account_no = Account_no;
		this->account_type = account_type;
		this->balance = balance;
		this->customer_Name = customer_Name;
		nextptr = NULL;
	}
};
class Bank {
private:
	AccountNode* headptr;
public:
	Bank() {
		headptr = NULL;
	}
	bool isEmpty() {
		if (headptr == NULL) {
			cout << "List Is Empty : " << endl;
			return true;
		}
		else
			return false;
	}
	void create_Account(AccountNode*newnode) {
		if (!isEmpty()) {
			AccountNode* temp = headptr;
			while (temp->nextptr!= NULL) {
				temp = temp->nextptr;
			}
			temp->nextptr = newnode;
		}
		else{
			headptr = newnode;
		}
		
	}

	void close_Account(int Account_no) {
		if (isEmpty()) {
			return;
		}
		if (headptr->Account_no == Account_no) {
			AccountNode* temp = headptr;
			headptr = headptr->nextptr;
			delete temp;
			return;
		}
		AccountNode* temp = headptr;
		while (temp->nextptr != nullptr && temp->nextptr->Account_no == Account_no) {
			temp = temp->nextptr;
		}
		if (temp->nextptr == nullptr) {
			cout << "Account Not Found: " << endl;
			return;
		}
		AccountNode* _delete = temp->nextptr;
		temp->nextptr = temp->nextptr->nextptr;
		delete _delete;
		cout << "Account Closed Successfully " << endl;
		void update_Account_Info(int Account_no, string customer_Name, string account_type, double balance) {
			AccountNode* temp = headptr;
			while (temp->nextptr != nullptr) {
				if(temp->Account_no)
				temp = temp->nextptr;
			}
		}
		
	}
};