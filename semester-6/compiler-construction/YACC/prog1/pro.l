%{
#include"pro.tab.h"
%}

%%

[c] {printf("token c \n"); return c;}
[d] {printf("token d \n"); return d;}
\n  {printf("token NL \n"); return NL;} 
.   { return yytext[0]; } 

%%

int yywrap(void)
{
return 1;
}

