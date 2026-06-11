#include<iostream>
#include<stack>
using namespace std;
string check(string s)
{
    stack<char>st;
    string result = "";
    for(char ch:s)
    {
        st.push(ch);
    }
    while(!st.empty())
    {
        result += st.top();
        st.pop();
    }
    return result;
}
int main()
{
    string s = "hello";
    cout<<check(s);
}