%{
#include <stdio.h>
int paren_count = 0;
%}

%%
[a-zA-Z][a-zA-Z0-9]*    { printf("Identifier: %s\n", yytext); }
[0-9]+                  { printf("Number: %s\n", yytext); }
"+"|"-"|"*"|"/"         { printf("Operator: %s\n", yytext); }
"("                     { printf("Operator: %s\n", yytext); paren_count++; }
")"                     { printf("Operator: %s\n", yytext); paren_count--; }
[ \t\n]                 {}
.                       { printf("Unknown character: %s\n", yytext); }
%%

int main() {
    printf("Enter an arithmetic expression:\n");
    yylex();
    
    if (paren_count > 0) {
        printf("Error: Unmatched parentheses. Expected ')' to close the expression.\n");
    } else if (paren_count < 0) {
        printf("Error: Extra ')' encountered.\n");
    }
    
    return 0;
}

int yywrap() {
    return 1;
}