INCLUDE Irvine32.inc
INCLUDELIB Irvine32.lib

.386
.model flat, stdcall
.stack 4096

ExitProcess PROTO, dwExitCode:DWORD

.data
    s1 byte "String: ", 0                ; Message to show original string
    s2 byte "Reversed String: ", 0      ; Message to show reversed string
    s3 byte "Enter a String: ", 0       ; Prompt message
    s4 byte 128 DUP (0)                 ; Input buffer for string (max 128 bytes)
    s4_length DWORD 0                   ; Stores length of input string

.code

; --------------------------
; reverse procedure
; Parameters:
;   [ebp+8]  = length of string (ecx)
;   [ebp+12] = pointer to string (esi)
; --------------------------
reverse PROC
    push ebp                  ; Save caller's base pointer
    mov ebp, esp              ; Create new stack frame

    mov ecx, [ebp + 8]        ; Load string length into ECX (loop counter)
    mov esi, [ebp + 12]       ; Load pointer to string into ESI

L1:
    movzx eax, byte ptr [esi] ; Get one character from string
    push eax                  ; Push it onto the stack
    add esi, 1                ; Move to next character
    loop L1                   ; Repeat for all characters

    mov ecx, [ebp + 8]        ; Reload length into ECX for reverse loop
    mov esi, [ebp + 12]       ; Reset ESI to beginning of string

L2:
    pop eax                   ; Pop a character from the stack
    mov [esi], al             ; Store it back into the string (reversed)
    add esi, 1                ; Move to next position
    loop L2                   ; Repeat for all characters

    mov esp, ebp              ; Restore stack pointer
    pop ebp                   ; Restore base pointer
    ret 8                     ; Clean up parameters (2 DWORDs = 8 bytes)
reverse ENDP

; --------------------------
; main procedure
; --------------------------
main PROC
    ; Prompt the user to enter a string
    mov edx, OFFSET s3
    call writestring

    ; Read input string into s4 buffer (max 255 characters)
    mov edx, OFFSET s4
    mov ecx, 255
    call readstring

    ; Save length of string in s4_length
    mov s4_length, eax

    ; Print a new line
    call crlf

    ; Print original string with label
    mov edx, OFFSET s1
    call writestring
    mov edx, OFFSET s4
    call writestring

    ; Call reverse procedure with (length, address)
    push offset s4           ; 2nd argument: address of string
    push s4_length           ; 1st argument: length of string
    call reverse

    ; Print a new line
    call crlf

    ; Print reversed string with label
    mov edx, OFFSET s2
    call writestring
    mov edx, OFFSET s4
    call writestring

    ; Exit the program
    INVOKE ExitProcess, 0
main ENDP

end main
