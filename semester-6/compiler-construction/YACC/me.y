%{
#include<stdio.h>
%}


%token Tc Td
%%

start: S {printf("Valid String:\n"); exit(0);}
;
S:C C    {printf ("Rule S->CC \n");}
;   
C:Tc C   {printf ("Rule C->TcC \n");} 
   |Td   {printf ("Rule C->Td \n");}    
;

%%

int main(){
printf("Enter the input string:\n");
yyparse();
return 0;
}

yyerror()
{
printf("invalid input string...");
exit(0);
}