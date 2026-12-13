INCLUDE Irvine32.inc             ; Include declarations for Irvine32 procedures
INCLUDELIB Irvine32.lib          ; Link Irvine32 library

.386                             ; Use 80386 instruction set
.model flat, stdcall             ; Memory model and calling convention
.stack 4096                      ; Reserve 4096 bytes for the stack

.data
    s1 byte "Enter first number: ", 0     ; Prompt message
    s2 byte "Enter second number: ", 0    ; Prompt message
    s3 byte "Before swap:", 0             ; Message shown before swap
    s4 byte "After swap:", 0              ; Message shown after swap
    s5 byte "First number: ", 0           ; Label for output
    s6 byte "Second number: ", 0          ; Label for output
    n1 dword ?                            ; Variable for first number
    n2 dword ?                            ; Variable for second number

.code

; --------------------------------------------
; swap PROC
; Purpose: Swaps two integers using their memory addresses
; Parameters:
;   [ebp + 8]  = address of first number
;   [ebp + 12] = address of second number
; --------------------------------------------
swap PROC
    push ebp                  ; Save base pointer (prologue)
    mov ebp, esp              ; Establish new base pointer for the stack frame

    mov eax, [ebp + 8]        ; eax = address of first number (n1)
    mov ecx, [ebp + 12]       ; ecx = address of second number (n2)

    mov edx, [eax]            ; edx = value at n1
    mov ebx, [ecx]            ; ebx = value at n2

    mov [eax], ebx            ; store value of n2 into n1
    mov [ecx], edx            ; store value of n1 into n2 (swap complete)

    mov esp, ebp              ; Restore stack pointer (epilogue)
    pop ebp                   ; Restore base pointer
    ret 8                     ; Clean up 8 bytes of parameters and return
swap ENDP

; --------------------------------------------
; main PROC
; Purpose: Takes two numbers from the user, swaps them using `swap`, and displays results
; --------------------------------------------
main PROC
    ; Prompt for and read the first number
    mov edx, offset s1        ; Load address of "Enter first number"
    call writestring          ; Display it
    call readint              ; Read user input into EAX
    mov n1, eax               ; Store it in n1

    ; Prompt for and read the second number
    mov edx, offset s2        ; Load address of "Enter second number"
    call writestring          ; Display it
    call readint              ; Read user input into EAX
    mov n2, eax               ; Store it in n2

    ; Print values before swapping
    mov edx, offset s3        ; Load "Before swap:"
    call writestring
    call crlf                 ; Print newline

    mov edx, offset s5        ; Print "First number: "
    call writestring
    mov eax, n1               ; Load n1
    call writedec             ; Print the value
    call crlf

    mov edx, offset s6        ; Print "Second number: "
    call writestring
    mov eax, n2               ; Load n2
    call writedec             ; Print the value
    call crlf

    ; Call swap procedure
    push offset n2            ; Push address of n2
    push offset n1            ; Push address of n1
    call swap                 ; Call the swap procedure

    ; Print values after swapping
    mov edx, offset s4        ; Load "After swap:"
    call writestring
    call crlf

    mov edx, offset s5        ; Print "First number: "
    call writestring
    mov eax, n1               ; Load updated n1
    call writedec             ; Print the value
    call crlf

    mov edx, offset s6        ; Print "Second number: "
    call writestring
    mov eax, n2               ; Load updated n2
    call writedec             ; Print the value
    call crlf

    ret                       ; Return from main
main ENDP

END main                     ; Mark program entry point
