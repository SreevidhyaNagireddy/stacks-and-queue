#include<iostream>
#include<stack>
#include<unordered_map>
using namespace std;
bool check(string s){
    stack<char>st;
    unordered_map<char, char> pairs = {
        {')', '('},
        {']', '['},
        {'}', '{'}
    };

    for (char ch: s)
    {
        if (ch == '(' || ch == '{' || ch == '[')
        {
            st.push(ch);
        }
        else if(ch == ')' || ch == '}' || ch == ']')
        {
            if(st.empty() || st.top() != pairs[ch])
            {
                return false;
            }
            else{
                st.pop();
            }
        }
        else{
            cout<<"stack is empty";
        }
    }
    return st.empty();
}
int main()
{
    string s = {"{{()}}"};
    cout<<check(s);
}