#include <iostream>
using namespace std;

const int MAX_SIZE = 100;

class Stack
{
    int array[MAX_SIZE];
    int top_of_stack;

public:
    Stack()
    {
        top_of_stack = -1; 
    }

    bool isEmpty()
    {
        return top_of_stack == -1;
    }

    bool isFull()
    {
        return top_of_stack == MAX_SIZE - 1;
    }

    void push(int element)
    {
        if (isFull())
        {
            cout << "Stack overflow! Cannot push element." << endl;
            return;
        }
        array[++top_of_stack] = element; // Increment first, then assign the value
        cout << "Pushed Element: " << element << endl;
    }

    void pop()
    {
        if (isEmpty())
        {
            cout << "Stack underflow! Cannot pop element." << endl;
            return;
        }
        cout << "Popped Element: " << array[top_of_stack--] << endl; // Output the popped element
    }

    void peek()
    {
        if (isEmpty())
        {
            cout << "Stack is empty." << endl;
            return;
        }
        cout << "Top of Stack: " << array[top_of_stack] << endl;
    }
};

int main()
{
    Stack stack;
    stack.push(1);
    stack.push(2);
    stack.push(3);
    stack.peek();
    stack.pop();
    stack.peek();
    stack.pop();
    stack.peek();
    stack.pop();
    stack.peek();

    return 0;
}
