INCLUDE Irvine32.inc             ; Include Irvine32 macros
INCLUDELIB Irvine32.lib          ; Link to Irvine32 library

.386
.model flat, stdcall             ; Use flat memory model with stdcall convention
.stack 4096                      ; Allocate 4KB stack space
ExitProcess PROTO, dwExitCode:DWORD ; Declare ExitProcess prototype for graceful exit

.data
    s1 byte "Original String: ", 0
    s2 byte "Reversed String: ", 0
    s3 byte "Enter a String: ", 0
    s4 byte "This string is palindrome.", 0
    s5 byte "This string is not palindrome.", 0
    s6 byte 255 DUP (0)         ; String input buffer of size 255
    s6_length DWORD 0           ; To store length of entered string

.code

; -----------------------------------------------------------------
; palindrome PROC
; Checks whether a given string is a palindrome
; Parameters:
;   - String: pointer to input string
;   - length_of_string: number of characters in string
; Uses a local buffer to reverse the string using stack operations
; -----------------------------------------------------------------
palindrome PROC String:ptr byte, length_of_string:DWORD

LOCAL Reversed[255]:BYTE         ; Local array to hold reversed string

    ; Push each character of the input string onto the stack
    mov ecx,length_of_string     ; Loop counter = string length
    mov esi,String               ; ESI points to the input string

L1:                              
    movzx eax,byte ptr [esi]     ; Load a character into EAX (zero-extend)
    push eax                     ; Push it to the stack
    add esi,1                    ; Move to next character
    loop L1                      ; Repeat until all characters pushed

    ; Pop characters from stack to build reversed string
    mov ecx,length_of_string     ; Reset loop counter
    LEA esi,Reversed             ; ESI points to the start of Reversed

L2:
    pop eax                      ; Pop character from stack
    mov [esi],al                 ; Store it in Reversed buffer
    add esi,1                    ; Move to next byte in Reversed
    loop L2

    ; Compare original and reversed string character by character
    mov ecx,length_of_string     ; Reset loop counter
    mov esi,String               ; ESI = original string
    LEA edi,Reversed             ; EDI = reversed string

L3:
    movzx eax,byte ptr [esi]     ; Load character from original
    movzx ebx,byte ptr [edi]     ; Load character from reversed
    cmp al,bl                    ; Compare characters
    jne elses                    ; If not equal, it's not a palindrome
    add esi,1                    ; Move to next character in original
    add edi,1                    ; Move to next character in reversed
    loop L3                      ; Repeat until all characters compared

    ; If all characters matched, it's a palindrome
    mov edx,offset s4
    call WriteString
    call Crlf
    jmp end_case

elses:                           ; Handles non-palindrome case
    mov edx,offset s5
    call WriteString
    call Crlf

end_case:                        ; Print original and reversed strings
    mov edx,offset s1
    call WriteString
    call Crlf
    mov edx,String               ; Print original string
    call WriteString
    call Crlf
    mov edx,offset s2
    call WriteString
    call Crlf
    LEA edx,Reversed             ; Print reversed string
    call WriteString

    ret                          ; Return from procedure
palindrome ENDP

; -----------------------------------------------------------------
; main PROC
; Entry point of the program
; Prompts user, reads input, and calls palindrome check function
; -----------------------------------------------------------------
main PROC
    mov edx, OFFSET s3
    call WriteString             ; Prompt: Enter a string

    mov edx, OFFSET s6           ; Point EDX to buffer for storing input
    mov ecx, 255                 ; Maximum string length to read
    call ReadString              ; Read user input into s6
    mov s6_length, eax           ; Store actual length of string read

    call Crlf                    ; Move to new line

    INVOKE palindrome, OFFSET s6, s6_length  ; Call palindrome procedure

    INVOKE ExitProcess, 0        ; Gracefully exit program
main ENDP

END main                         ; End of program
