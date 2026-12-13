%{ 
  #include<stdio.h>
%}

%token ID NUM NL
%left '+'
%left '*' 

%%

grammar:exp NL {printf("It is a valid arithmatic exp. \n"); exit(0);}
;
exp:exp '+' exp  {printf("exp->exp + exp \n"); }
   |exp '*' exp  {printf("exp->exp * exp \n"); } 
   |NUM          {printf("exp->NUM \n"); } 
   |ID           {printf("exp->ID \n"); }
;

%%

int main(){
printf("Enter Arithmetic Expression: \n");
yyparse();
return 0;
}

yyerror()
{
printf("error in expression \n");
exit(0);
}
