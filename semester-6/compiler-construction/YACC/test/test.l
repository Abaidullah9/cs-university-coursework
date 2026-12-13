
%{
#include<test.tab.h>
%}
let [a-z]
dig [0-9]

%%
{let} {printf("letter\n"); return ID;}
{dig} {printf("Num\n"); return NUM;}
"+"   {printf("Plus\n"); return '+';}
"*"   {printf("Mul"); return '*';}
\n    {printf("NL"); return NUM;}
.     {return yytext[0];}

%%

int yywrap(void)
{return 1;}