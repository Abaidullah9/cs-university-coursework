%{
#include"pro1.tab.h"

%}

let [a-z]
dig [0-9]

%%
[ \t]+
{let}  {printf("ID\n"); return ID;}
{dig}  {printf("NUM\n"); return NUM;}
"+"  {printf ("plus\n"); return '+';}
"*"  {printf ("mult\n"); return '*';}
\n   {printf ("NL\n"); return NL;} 
. { return yytext[0];}

%%

int yywrap(void){
return 1;
}
