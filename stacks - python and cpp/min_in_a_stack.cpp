#include<iostream>
#include<stack>
#include<climits>
using namespace std;
class solution{
    stack<int>st;
    int ele;
    public:
    solution(){
        while(!st.empty())
        {
            st.pop();
        }
        ele = INT_MAX;
    }
    void push(int x)
    {
        if(st.empty()){
            st.push(x);
            ele = x;
        }
        else if (x>ele)
        {
            st.push(x);
        }
        else{
            st.push(2*x - ele);
            ele = x;
        }
    }
    void pop(){
        if(st.empty())
        {
            return;
        }
        int top = st.top();
        st.pop();
        if(top < ele)
        {
            ele = (2*ele - top);
        }
    }
    int top()
    {
        if(st.empty())
        {
            return -1;
        }
        int top = st.top();
        if(top>ele)
        {
            return top;
        }
        else{
            return ele;
        }
    }
    int getMin() {
        if (st.empty()) return -1;
        return ele;
    }
};
int main()
{
    solution s;
    s.push(5);
    s.push(2);
    s.push(3);
    s.push(1);

    cout << s.getMin() << endl; 
    s.pop();
    cout << s.getMin() << endl; 
    cout << s.top() << endl; 
    return 0;
}
