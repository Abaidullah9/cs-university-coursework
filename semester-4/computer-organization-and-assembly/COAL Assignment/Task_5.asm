INCLUDE Irvine32.inc              ; Include Irvine32 macros and procedures
INCLUDELIB Irvine32.lib           ; Link with Irvine32 library

.386                              ; Use 80386 instruction set
.model flat, stdcall              ; Flat memory model with stdcall convention
.stack 4096                       ; Allocate 4KB stack

.data                             ; Section for initialized data
    t1 byte "Number is : ", 0
    s1 byte "Enter first number: ", 0
    s2 byte "Enter second number: ", 0
    s3 byte "Enter an operator (+,-,*,/): ", 0
    s4 byte "Invalid operator", 0
    s5 byte "Result: ", 0
    op byte 0                     ; Variable to store the operator
    n1 dword ?                    ; First input number
    n2 dword ?                    ; Second input number

.code

; --------------------------------------------------
; add_function: Adds two numbers
; Receives: n1 in [ebp+8], n2 in [ebp+12]
; Returns: result in EAX
; --------------------------------------------------
add_function PROC
    push ebp
    mov ebp, esp                 ; Set up stack frame
    mov eax, [ebp + 8]          ; Load n1 into eax
    add eax, [ebp + 12]         ; Add n2 to eax
    mov esp, ebp                ; Restore stack pointer
    pop ebp
    ret 8                       ; Clean up 8 bytes of arguments
add_function ENDP

; --------------------------------------------------
; sub_function: Subtracts second number from first
; Returns: result in EAX
; --------------------------------------------------
sub_function PROC
    push ebp
    mov ebp, esp
    mov eax, [ebp + 8]          ; Load n1
    sub eax, [ebp + 12]         ; Subtract n2
    pop ebp
    ret 8
sub_function ENDP

; --------------------------------------------------
; mul_function: Multiplies two numbers
; Returns: result in EAX
; --------------------------------------------------
mul_function PROC
    push ebp
    mov ebp, esp
    mov eax, [ebp + 8]          ; Load n1
    imul eax, [ebp + 12]        ; Multiply with n2
    pop ebp
    ret 8
mul_function ENDP

; --------------------------------------------------
; div_function: Divides first number by second
; Returns: quotient in EAX
; --------------------------------------------------
div_function PROC
    push ebp
    mov ebp, esp
    mov eax, [ebp + 8]          ; Load n1 (dividend)
    cdq                         ; Sign extend EAX into EDX for division
    mov ebx, [ebp + 12]         ; Load n2 (divisor)
    idiv ebx                    ; Divide EDX:EAX by EBX
    pop ebp
    ret 8
div_function ENDP

; --------------------------------------------------
; main: Entry point of the program
; --------------------------------------------------
main PROC
    ; Prompt and read first number
    mov edx, offset s1
    call writestring
    call readint
    mov n1, eax                 ; Store into n1

    ; Prompt and read second number
    mov edx, offset s2
    call writestring
    call readint
    mov n2, eax                 ; Store into n2

operator_input:
    ; Prompt and read operator character
    mov edx, offset s3
    call writestring
    call readchar              ; Read one character
    call writechar             ; Echo the character
    mov op, al                 ; Store it in 'op'

    ; Check which operator was entered
    cmp op, '+'
    je add_call
    cmp op, '-'
    je sub_call
    cmp op, '*'
    je mul_call
    cmp op, '/'
    je div_call

    ; If operator is invalid, show error and re-prompt
    call crlf
    mov edx, offset s4
    call writestring
    call crlf
    jmp operator_input

; ----------------------------
; Call appropriate function
; ----------------------------
add_call:
    push n2
    push n1
    call add_function
    jmp ending

sub_call:
    push n2
    push n1
    call sub_function
    jmp ending

mul_call:
    push n2
    push n1
    call mul_function
    jmp ending

div_call:
    push n2
    push n1
    call div_function

ending:
    ; Display the result
    call crlf
    mov edx, offset s5
    call writestring
    call writeint              ; Print value in EAX (result)

main ENDP
END main
