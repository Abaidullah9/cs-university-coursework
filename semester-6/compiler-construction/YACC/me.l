%{
#include"me.tab.h"
%}

%%

[c] {printf("token c\n"); return Tc;}
[d] {printf("token d\n"); return Td;}
.   {return yytext[0];}
%%

int yywrap(void){
return 1;
}