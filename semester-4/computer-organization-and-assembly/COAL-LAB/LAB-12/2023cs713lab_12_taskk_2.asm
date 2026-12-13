.MODEL SMALL
.STACK 100H
.DATA
newline DB 13,10,'$'
.CODE

; Define macro
mPrintChar MACRO char, count
    LOCAL print_loop
    MOV CX, count
print_loop:
    MOV DL, char
    MOV AH, 02H
    INT 21H
    LOOP print_loop
ENDM

MAIN PROC
    MOV AX, @DATA
    MOV DS, AX

    ; Use the macro
    mPrintChar 'X', 20

    ; New line
    LEA DX, newline
    MOV AH, 09H
    INT 21H

    MOV AH, 4CH
    INT 21H
MAIN ENDP
END MAIN
