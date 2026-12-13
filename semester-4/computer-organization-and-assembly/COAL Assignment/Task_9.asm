INCLUDE Irvine32.inc              ; Include macros and declarations for Irvine32 library
INCLUDELIB Irvine32.lib           ; Link Irvine32 library to access I/O functions

.386
.model flat, stdcall              ; Flat memory model and stdcall convention
.stack 4096                       ; Stack size = 4KB

ExitProcess PROTO, dwExitCode:DWORD ; Declare ExitProcess for program exit

.data
    s1 BYTE "Enter n: ", 0           ; Prompt for the input number (n)
    s2 BYTE "Fibonacci(n) = ", 0     ; Label for Fibonacci result output
    n DWORD ?                        ; Variable to hold the input number (n)

.code

; ------------------------------------------------------------
; fibonacci Procedure
; Computes Fibonacci number for the given input 'num'
; using recursion
; Parameters:
;   num  - The number for which Fibonacci is calculated
; Returns:
;   EAX  - Fibonacci of the input number
; ------------------------------------------------------------
fibonacci PROC num: DWORD
    LOCAL f1: DWORD, f2: DWORD        ; Local variables to hold Fibonacci values for (n-1) and (n-2)

    cmp num, 0                        ; Compare num with 0
    je case_0                         ; If num == 0, jump to case_0 (Fibonacci(0) = 0)

    cmp num, 1                        ; Compare num with 1
    je case_1                         ; If num == 1, jump to case_1 (Fibonacci(1) = 1)

    mov eax, num                       ; Load the input num into eax
    dec eax                            ; Decrement num by 1
    INVOKE fibonacci, eax              ; Recursive call to fibonacci(num-1)
    mov f1, eax                        ; Store Fibonacci(num-1) result in f1

    mov eax, num                       ; Load input num again
    sub eax, 2                         ; Decrement num by 2 (num-2)
    INVOKE fibonacci, eax              ; Recursive call to fibonacci(num-2)
    mov f2, eax                        ; Store Fibonacci(num-2) result in f2

    add eax, f1                        ; Add Fibonacci(num-1) and Fibonacci(num-2) to get Fibonacci(num)
    ret                                 ; Return the result in eax

case_0:
    mov eax, 0                        ; If num == 0, return 0 (Fibonacci(0) = 0)
    ret

case_1:
    mov eax, 1                        ; If num == 1, return 1 (Fibonacci(1) = 1)
    ret
fibonacci ENDP

; ------------------------------------------------------------
; main Procedure
; Prompts user for an integer 'n' and calls the fibonacci
; function to calculate Fibonacci(n), then prints the result
; ------------------------------------------------------------
main PROC
    mov edx, OFFSET s1               ; Display the prompt "Enter n: "
    call writestring
    call readint                     ; Read the integer input into eax
    mov n, eax                        ; Store the input value in variable n

    ; ------ Call Fibonacci Procedure ------
    INVOKE fibonacci, n               ; Call fibonacci(n) to calculate Fibonacci(n)
    call crlf                         ; Print a newline

    mov edx, OFFSET s2               ; Print "Fibonacci(n) = "
    call writestring
    call writedec                     ; Print the Fibonacci result stored in eax
    call crlf                         ; Print a newline

    ; ------ Exit Program ------
    INVOKE ExitProcess, 0            ; Exit the program
main ENDP

end main
