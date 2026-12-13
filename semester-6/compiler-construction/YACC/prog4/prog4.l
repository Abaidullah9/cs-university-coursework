%{
	#include"prog4.tab.h"
%}

%%

[a]  {printf("token a\n"); return a;}  
[b]  {printf("token b\n"); return b;}
\n   {printf("token NL\n"); return NL;}  
.    {return yytext[0];}

%%

int yywrap(void)
{
return 1;
}