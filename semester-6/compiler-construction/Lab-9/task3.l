%{
#include <stdio.h>
int vowel_count = 0;
int consonant_count = 0 ;
int punctuation_marks = 0;
%}
%%

[aeiouAEIOU][a-zA-Z]* { vowel_count++; }
[b-cd-fghj-np-tv-zB-DF-HJ-NP-TV-Z][a-zA-Z]* { consonant_count++; }
[.,!?;:()\"'] { punctuation_marks++; }
[ \t\n]                 { }
. ; /* Ignore any other characters */
%%
int main() {
    printf("Enter a string (Ctrl+D to end):\n");
    yylex();
    printf("Vowels: %d\n", vowel_count);
    printf("Consonants: %d\n", consonant_count);
    printf("Punctuation Marks: %d\n", punctuation_marks);
    return 0;
}
int yywrap() {
    return 1;
}