%{
#include <stdio.h>
%}

%%
"//".*              {}
[0-9]+              { printf("Integer: %s\n", yytext); }
"+"                 { printf("Operator: +\n"); }
"-"                 { printf("Operator: -\n"); }
"*"                 { printf("Operator: *\n"); }
"/"                 { printf("Operator: /\n"); }
[ \t\n]             {  }
.                   { printf("Unknown character: %s\n", yytext); }
%%

int main() {
    printf("Enter your expression (Ctrl+D to end):\n");
    yylex();
    return 0;
}

int yywrap() {
    return 1;
}