%{
#include<stdio.h>
%}
  
%token NUM CR

%left '+' 
%left '*' 

%%

lines:	lines line 
	|line
	;
line:	expr CR {$$ = $1; printf("It is a valid arithmatic exp. \nResult= %d ",$$); exit(0);}
	;
expr:	expr '+' term   {$$ = $1+ $3;}
   	|term           {$$ = $1;}  
   	;
term:	term '*' factor {$$ = $1 * $3;}
	|factor         {$$ = $1;} 
	;
factor:	'(' expr ')'    {$$ = $2;}
	|NUM            {$$ = $1;  } 
%%

int main(){
printf("Enter Arithmetic Expression: \n");
yyparse();
getch();
return 0;
}

yyerror()
{
printf("error in expression \n");
exit(0);
}