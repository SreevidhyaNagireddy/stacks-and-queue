#include<iostream>
using namespace std;
class stack
{
    private:
    int *arr;
    int top;
    int capacity;

    public:
    stack(int size)
    {
        arr = new int[size];
        capacity = size;
        top = -1;
    }
    ~stack()
    {
        delete[] arr;
    }
    bool isEmpty()
    {
        return arr[top] == 0;
    }
    bool isFull()
    {
        return arr[top] == arr[capacity];
    }
    void push(int x)
    {
        if (isFull())
        {
            cout<<"stack is full";
        }
        else{
            arr[++top] = x;
        }
    }
    int pop()
    {
        if (isEmpty())
        {
            cout<<"stack is empty";
        }
        else{
            return arr[top--];
        }
    }
    int peek()
    {
        if (isEmpty())
        {
            cout<<"stack is empty";
        }
        else{
            cout<<arr[top];
        }
    }
    void display()
    {
        if(isEmpty())
        {
            cout<<"stack is empty";
        }
        else{
            for(int i = 0;i<=top;i++)
            {
                cout<<arr[i]<<" ";
            }
        }
    }
};
int main() {
    stack s(5); // stack of capacity 5

    s.push(10);
    s.push(20);
    s.push(30);
    s.display();

    cout << "Top element: " << s.peek() << endl;

    cout << "Popped element: " << s.pop() << endl;
    s.display();

    return 0;
}