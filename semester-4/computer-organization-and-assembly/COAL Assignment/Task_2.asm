INCLUDE Irvine32.inc
INCLUDELIB Irvine32.lib

.386
.model flat, stdcall
.stack 4096

.data
    s1 byte "Enter size of array: ", 0           ; Prompt for array size
    s2 byte "Enter a number: ", 0                ; Prompt for each number
    s3 byte "Array: ", 0                         ; Label before printing array
    s4 byte "The maximum element is: ", 0        ; Label before printing max
    n dword ?                                    ; Variable to store array size
    arr dword 255 DUP(?)                         ; Array of max 255 integers (uninitialized)

.code

; -------------------------------
; Procedure: max_arr
; Parameters:
;   [ebp+8]  -> pointer to array
;   [ebp+12] -> count of elements
; Returns:
;   EAX = maximum value in the array
; -------------------------------
max_arr PROC
    push ebp
    mov ebp, esp

    mov esi, [ebp+8]      ; Load pointer to array into ESI
    mov ecx, [ebp+12]     ; Load number of elements into ECX
    mov eax, [esi]        ; Initialize EAX with the first element (max = arr[0])

L3:
    cmp eax, [esi+4]      ; Compare current max (EAX) with next element
    jnb L4                ; If current max >= next, skip updating EAX
    mov eax, [esi+4]      ; Else, update EAX with new max

L4:
    add esi, 4            ; Move to next array element
    loop L3               ; Repeat ECX-1 times (we already read the first element)

    mov esp, ebp          ; Restore stack
    pop ebp
    ret 8                 ; Clean up 2 parameters (2×DWORD)
max_arr ENDP

; -------------------------------
; Main Program
; -------------------------------
main PROC
    ; Prompt for array size
    mov edx, offset s1
    call writestring
    call readint
    mov n, eax            ; Store user input (array size) in n

    ; Input loop to read array elements
    mov ecx, n            ; Set loop counter
    mov esi, offset arr   ; Set ESI to start of array
    mov edx, offset s2    ; Prompt message for input
L1:
    call writestring
    call readint
    mov [esi], eax        ; Store number in array
    add esi, 4            ; Move to next array slot
    loop L1

    ; Output the array elements
    mov ecx, n            ; Loop counter again
    mov esi, offset arr   ; Reset ESI to start of array
    mov edx, offset s3
    call writestring      ; Print "Array: "
L2:
    mov eax, [esi]        ; Load array element into EAX
    call writedec         ; Print number
    call writechar        ; Add space or newline (optional)
        mov al, 32        ; ASCII space
        call writechar
    add esi, 4
    loop L2

    ; Call max_arr to find the maximum element
    push n                ; Push number of elements
    push offset arr       ; Push address of array
    call max_arr          ; Result (max) is returned in EAX

    ; Output the maximum value
    call crlf
    mov edx, offset s4    ; Print "The maximum element is: "
    call writestring
    call writedec         ; Print max value in EAX

    ret
main ENDP

end main
