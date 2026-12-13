%{
	#include<stdio.h>
        #include<stdlib.h>  
%}

%token c d NL 

%%

start: S NL  {printf ("String parse successfully"); exit(0);}
;
S: C C       {printf ("S->CC \n");}
;
C: c C      {printf ("C->cC \n");}
 | d        {printf ("C->d \n");} 
;

%%

int main(){
printf ("Enter the input string \n");
yyparse();
// getch();
return 0;
}

yyerror()
{
 printf ("invalid string \n");
 exit(0);
}
