%{
#include"pro1.tab.h"

%}


dig [0-9]

%%

{dig}+ {yylval = atoi(yytext);  return NUM;}
"+"  {printf ("plus\n"); return '+';}
"*"  {printf ("mult\n"); return '*';}
\n   {printf ("NL\n"); return CR;} 


%%

int yywrap(void){
return 1;
}
