#include<iostream>
using namespace std;
class node{
    public:
    int data;
    node* next;
    node(int val)
    {
        data = val;
        next = nullptr;
    }
};
class stack{
    public:
    node* top = nullptr;
    bool isempty()
    {
        return top == 0;
    }
    void push(int val)
    {
        node* newnode = new node(val);
        newnode->next = top;
        top = newnode;
        cout<<val<<endl;
    }
    int pop()
    {
        if(isempty())
        {
            cout<<"stack is empty";
            return -1;
        }
        else{
            node* popped = top;
            top = top->next;
            delete popped;
            cout<<endl;
        }
    }
    int peek()
    {
        if(isempty())
        {
            cout<<"stack is empty";
            return -1;
        }
        return top->data;
    }
    void display()
    {
        if(isempty())
        {
            cout<<"stack is empty";
        }
        node* temp = top;
        while(temp)
        {
            cout<<temp->data<<"->";
            temp = temp->next;
        }
        cout<<endl;
    }
};
int main()
{
    stack s;
    s.push(1);
    s.push(2);
    s.push(3);
    s.push(4);
    s.push(5);
    s.push(6);
    s.display();
    s.peek();
    s.pop();
    s.pop();
    s.display();

}