%{
   #include<stdio.h>
   #include<stdlib.h>  	
%}

%token a b NL

%%
start : S NL  {printf("string parse sucessfully..\n"); exit(0); }
	;
S :a S b      {printf("S->aSb \n"); }
  |a b        {printf("S->ab \n"); }  
  ; 

%%

int main()
{
	printf("Enter input string:\n");
	yyparse();
        getch();
        return 0; 
}

yyerror()
{
	printf("Invalid string:\n");
}



