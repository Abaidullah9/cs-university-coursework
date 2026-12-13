.MODEL SMALL
.STACK 100H
.DATA

; Define the Student structure
Student STRUCT
    RegNum      DB 10 DUP(?)
    Name        DB 20 DUP(?)
    Marks       DW ?
Student ENDS

; Declare 3 students
stud1 Student <"21K001", "Ali             ", 85>
stud2 Student <"21K002", "Sara            ", 92>
stud3 Student <"21K003", "Bilal           ", 78>

TopperName      DB 20 DUP(?)
TopperReg       DB 10 DUP(?)
msgName         DB "Topper is: ", 0
newline         DB 13,10,'$'

.CODE
MAIN PROC
    MOV AX, @DATA
    MOV DS, AX

    ; Assume stud1 is topper
    MOV AX, stud1.Marks
    MOV SI, OFFSET stud1

    ; Compare with stud2
    CMP AX, stud2.Marks
    JGE CHECK3
    MOV AX, stud2.Marks
    MOV SI, OFFSET stud2

CHECK3:
    CMP AX, stud3.Marks
    JGE STORE_TOPPER
    MOV SI, OFFSET stud3

STORE_TOPPER:
    ; Copy Name
    LEA DI, TopperName
    MOV CX, 20
COPY_NAME:
    MOV AL, [SI + 10] ; skip RegNum (10 bytes)
    MOV [DI], AL
    INC SI
    INC DI
    LOOP COPY_NAME

    ; Reset SI to RegNum
    SUB SI, 20
    LEA DI, TopperReg
    MOV CX, 10
COPY_REG:
    MOV AL, [SI]
    MOV [DI], AL
    INC SI
    INC DI
    LOOP COPY_REG

    ; Display Topper
    LEA DX, msgName
    CALL PrintString
    LEA DX, TopperName
    CALL PrintString
    LEA DX, newline
    CALL PrintString

    MOV AH, 4CH
    INT 21H
MAIN ENDP

; ========================
; Procedures
; ========================
PrintString PROC
    MOV AH, 09H
    INT 21H
    RET
PrintString ENDP

END MAIN
