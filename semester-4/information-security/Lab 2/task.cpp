#include <iostream>
#include<cmath>
using namespace std;
int mod(int a, int b)
{
    return a % b;
}
// Operations in Modular Arithmetic:
// a + b mod n = ((a mod n) + (b mod n)) mod n
// a - b mod n = ((a mod n) - (b mod n)) mod n
// a * b mod n = ((a mod n) * (b mod n)) mod n
//(a)^b mod m = ((a mod m)^b) mod m
int modular_addition(int a, int b, int n)
{
    return ((a % n) + (b % n)) % n;
}
int modular_subtraction(int a, int b, int n)
{
    return ((a % n) - (b % n)) % n;
}
int modular_multiplication(int a, int b, int n)
{
    return ((a % n) * (b % n)) % n;
}
int modular_exponential(int a, int b, int n)
{
    return static_cast<int>(pow(a % n, b)) % n;
}
int main()
{
    string operation="2x^3 + 5x^2 + 7x + 5";
    int n=4,x=3;
    int result=0;
    for(int i=0;i<operation.length();i++){
        if(operation[i]=='x'&&operation[i+1]=='^'){
            int a=int(operation[i+2]),b=int(operation[i-1]);
            result=modular_multiplication(b,modular_exponential(x,a,n),n)+result;
        }
        else if(operation[i]=='x'&&operation[i+1]!='^'){
            int a=int(operation[i-1]);
            result=modular_multiplication(x,a,n)+result;
        }
        else
            result=modular_addition(result,int(operation[i]),n);

    }
    cout<<"Result :"<<result<<endl;
    
    return 0;
}