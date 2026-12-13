#include <iostream>
#include <string>
using namespace std;

class StateNode
{
public:
    string state;
    StateNode *prevptr;
    StateNode *nextptr;

    StateNode(string state)
    {
        this->state = state;
        prevptr = nullptr;
        nextptr = nullptr;
    }
};

class UndoRedo
{
private:
    StateNode *currentptr;

public:
    UndoRedo()
    {
        currentptr = nullptr;
    }

    // Check if there's a previous state for undo
    bool canUndo()
    {
        return currentptr != nullptr && currentptr->prevptr != nullptr;
    }

    // Check if there's a next state for redo
    bool canRedo()
    {
        return currentptr != nullptr && currentptr->nextptr != nullptr;
    }

    void addState(StateNode *newNode)
    {
        if (currentptr != nullptr)
        {
            // Clear the redo trail
            StateNode *temp = currentptr->nextptr;
            while (temp != nullptr)
            {
                StateNode *toDelete = temp;
                temp = temp->nextptr;
                delete toDelete;
            }
            currentptr->nextptr = nullptr;

            // Link the new node
            currentptr->nextptr = newNode;
            newNode->prevptr = currentptr;
        }

        // Update the current pointer
        currentptr = newNode;

        cout << "State added: " << currentptr->state << endl;
    }

    // Undo: Move to the previous state
    void undo()
    {
        if (!canUndo())
        {
            cout << "No previous states to undo to." << endl;
            return;
        }
        currentptr = currentptr->prevptr;
        cout << "Undo: Moved to state: " << currentptr->state << endl;
    }

    // Redo: Move to the next state
    void redo()
    {
        if (!canRedo())
        {
            cout << "No next states to redo to." << endl;
            return;
        }
        currentptr = currentptr->nextptr;
        cout << "Redo: Moved to state: " << currentptr->state << endl;
    }

    // Display the current state
    void displayCurrentState()
    {
        if (currentptr == nullptr)
        {
            cout << "No current state." << endl;
        }
        else
        {
            cout << "Current state: " << currentptr->state << endl;
        }
    }

    // Check if there is only one state
    bool isOnlyOneState()
    {
        return currentptr != nullptr && currentptr->prevptr == nullptr && currentptr->nextptr == nullptr;
    }
};

int main()
{
    UndoRedo states;
    int choice;
    string stateDescription;
    int stateCount = 1;

    do
    {
        cout << "\nMenu:\n";
        cout << "1. Add new state\n";
        cout << "2. Undo\n";
        cout << "3. Redo\n";
        cout << "4. Display current state\n";
        cout << "5. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;
        cin.ignore();

        switch (choice)
        {
        case 1:
        {
            StateNode *newNode = new StateNode("State " + to_string(stateCount++));
            states.addState(newNode);
        }
        break;
        case 2:
            states.undo();
            break;
        case 3:
            states.redo();
            break;
        case 4:
            states.displayCurrentState();
            break;
        case 5:
            cout << "Exiting...\n";
            break;
        default:
            cout << "Invalid choice! Please try again.\n";
        }
    } while (choice != 5);

    return 0;
}
