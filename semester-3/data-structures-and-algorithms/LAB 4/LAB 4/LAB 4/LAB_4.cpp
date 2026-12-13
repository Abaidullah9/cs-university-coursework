#include<iostream>
using namespace std;
class Node {
public:
	int data;
	Node* nextptr;
	Node* prevptr;

	Node(int data) {
		this->data = data;
		nextptr = NULL;
		prevptr = NULL;
	}
};
class DLL {
private:
	Node* headptr;
public:
	DLL() { headptr = nullptr; }
	bool isEmpty() {
		if (headptr == nullptr) {
			return true;
		}
		else
			return false;
	}
	void insert_at_head(Node* newnode)
	{
		if (!isEmpty())
		{
			headptr->prevptr = newnode;
			newnode->nextptr = headptr;
			headptr = newnode;
		}
		else
			headptr = newnode;
	}
	void insert_at_tail(Node* newnode) {
		if (!isEmpty()) {
			Node* runptr = headptr;
			while (runptr->nextptr != nullptr) {
				runptr = runptr->nextptr;
			}
			runptr->nextptr = newnode;
			newnode->prevptr = runptr;
		}
		else
			headptr = newnode;
	}
	void insert_at_any_position(Node* newnode, int position) {
		if (position == 0 || isEmpty()) {
			insert_at_head(newnode);
			return;
		}

		else if (!isEmpty()) {
			Node* runptr = headptr;
			int count = 0;
			while (runptr != nullptr) {
				if (count == position) {
					break;
				}
				runptr = runptr->nextptr;
				count++;
			}
			if (runptr == nullptr || runptr->nextptr == nullptr) {
				insert_at_tail(newnode);
			}
			else {
				newnode->prevptr = runptr->prevptr;
				newnode->nextptr = runptr;
				runptr->prevptr->nextptr = newnode;
				runptr->prevptr = newnode;
			}
		}
		else
			headptr = newnode;
	}
	void delete_at_head() {
		if (isEmpty()) {
			return;
		}
		Node* tempptr = headptr;
		if (headptr->nextptr != nullptr) {
			headptr = headptr->nextptr;
			headptr->prevptr = nullptr;
		}
		delete tempptr;
	}
	void delete_at_tail() {
		if (!isEmpty()) {
			Node* runptr = headptr;

			// If there is only one node, delete the head
			if (runptr->nextptr == nullptr) {
				headptr = nullptr;
				return;
			}
			// Traverse to the last node
			while (runptr->nextptr != nullptr) {
				runptr = runptr->nextptr;
			}
			// Adjust the previous node's next pointer to null
			runptr->prevptr->nextptr = nullptr;

			// Delete the last node
			delete runptr;
		}
	}

	void delete_at_any_position(int position) {
		if (isEmpty()) {
			cout << "List is empty, cannot delete." << endl;
			return;
		}

		// Deleting the head if position is 0
		if (position == 0) {
			headptr = nullptr;
			return;
		}

		int count = 0;
		Node* runptr = headptr;

		// Traverse the list to find the node at the given position
		while (runptr != nullptr && count < position) {
			runptr = runptr->nextptr;
			count++;
		}

		// If position is out of bounds
		if (runptr == nullptr) {
			cout << "Position out of bounds." << endl;
			return;
		}

		// Deleting the tail node
		if (runptr->nextptr == nullptr) {
			delete_at_tail();
			return;
		}

		// Normal case: Deleting a node in the middle
		runptr->prevptr->nextptr = runptr->nextptr;
		if (runptr->nextptr != nullptr) {
			runptr->nextptr->prevptr = runptr->prevptr;
		}

		// Disconnect the node from the list
		delete runptr;
	}

	int searchbyvalue(int value) {
		int count = 0;
		if (!isEmpty()) {
			Node* runptr = headptr;

			while (runptr->nextptr != nullptr) {
				if (value == runptr->data) {
					break;
				}
				runptr = runptr->nextptr;
				count++;
			}
		}
		return count;
	}
	void reversenodedisplay() {
		if (!isEmpty()) {
			Node* runptr = headptr;
			while (runptr->nextptr != nullptr) {
				runptr = runptr->nextptr;
			}
			while (runptr->prevptr != headptr->prevptr) {
				cout << runptr->data << " ";
				runptr = runptr->prevptr;
			}
			cout << runptr->data;

		}
	}
	void display() {
		if (isEmpty()) {
			cout << "List is empty!" << endl;
			return;
		}
		Node* runptr = headptr;
		while (runptr != nullptr) {
			cout << runptr->data << " ";
			runptr = runptr->nextptr;
		}
		cout << endl;
	}
};
int main() {
	DLL dll;

	// Insert some nodes at the head
	dll.insert_at_head(new Node(10));
	dll.insert_at_head(new Node(20));
	dll.insert_at_head(new Node(30));

	cout << "List after inserting at head: ";
	dll.display();

	// Insert some nodes at the tail
	dll.insert_at_tail(new Node(40));
	dll.insert_at_tail(new Node(50));

	cout << "List after inserting at tail: ";
	dll.display();

	//	 Insert node at position 2
	dll.insert_at_any_position(new Node(25), 0);

	cout << "List after inserting 25 at position : ";
	dll.display();

	// Delete node at head
	dll.delete_at_head();
	cout << "List after deleting at head: ";
	dll.display();

	// Delete node at tail
	dll.delete_at_tail();
	cout << "List after deleting at tail: ";
	dll.display();

	// Delete node at position 0
	dll.delete_at_any_position(0);
	cout << "List after deleting node at position 0: ";
	dll.display();

	// Search for a value
	int searchVal = 25;
	int position = dll.searchbyvalue(searchVal);
	if (position != -1) {
		cout << "Value " << searchVal << " found at position " << position << endl;
	}
	else {
		cout << "Value " << searchVal << " not found in the list" << endl;
	}
	dll.reversenodedisplay();

	return 0;
}