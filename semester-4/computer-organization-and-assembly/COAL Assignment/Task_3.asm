INCLUDE Irvine32.inc           ; Include Irvine32 library for basic I/O
INCLUDELIB Irvine32.lib

.386
.model flat, stdcall           ; 32-bit flat memory model
.stack 4096                    ; Reserve 4KB for the stack

.data
    s1 byte "Enter a number: ", 0     ; Prompt for input
    s2 byte "Factorial = ", 0         ; Output label for result
    n dword ?                         ; Variable to store the number entered by user

.code

; ----------------------------------------------------------
; Procedure: factorial
; Purpose: Computes the factorial of a number recursively
; Input: [ebp + 8] = integer n
; Output: eax = factorial(n)
; ----------------------------------------------------------
factorial PROC
    push ebp                 ; Save old base pointer
    mov ebp, esp             ; Set new base pointer (standard function prologue)

    mov eax, [ebp + 8]       ; Move the input argument (n) into EAX
    cmp eax, 1               ; Compare n with 1
    jbe base_case            ; If n <= 1, jump to base case (factorial = 1)

    ; Recursive case
    dec eax                  ; eax = n - 1
    push eax                 ; Push (n - 1) as the argument for recursive call
    call factorial           ; Call factorial(n - 1)
    mov ebx, [ebp + 8]       ; ebx = original n (from caller’s argument)
    mul ebx                  ; eax = eax * n (result * n)

    jmp end_factorial        ; Jump to end (cleanup and return)

base_case:
    mov eax, 1               ; factorial(0) or factorial(1) = 1

end_factorial:
    mov esp, ebp             ; Restore stack pointer
    pop ebp                  ; Restore old base pointer
    ret 4                    ; Clean up the 4-byte argument pushed earlier
factorial ENDP

; ----------------------------------------------------------
; Main Procedure
; ----------------------------------------------------------
main PROC
    ; Prompt the user to enter a number
    mov edx, offset s1       ; Load address of prompt string
    call writestring         ; Print the prompt
    call readint             ; Read an integer from the user
    mov n, eax               ; Store input into variable `n`

    ; Call factorial(n)
    push n                   ; Push input number onto the stack
    call factorial           ; Call factorial function; result in EAX

    ; Print result
    mov edx, offset s2       ; Load label "Factorial = "
    call writestring         ; Print it
    call writedec            ; Print value in EAX (factorial result)

    ret                      ; Return from main (optional for Irvine32)
main ENDP

end main
; End of program