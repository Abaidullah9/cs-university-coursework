INCLUDE Irvine32.inc              ; Include macros and declarations
INCLUDELIB Irvine32.lib           ; Link Irvine32 library

.386
.model flat, stdcall              ; Flat memory model and stdcall convention
.stack 4096                       ; Stack size = 4KB

ExitProcess PROTO, dwExitCode:DWORD ; Declare ExitProcess for program exit

.data
    s1 byte "Enter n for the size of array: ", 0  ; Prompt for size of array
    s2 byte "Enter elements of array: ", 0         ; Prompt for array elements
    s3 byte "Original array: ", 0                   ; Label for original array output
    s4 byte "Sorted array: ", 0                     ; Label for sorted array output

    N DWORD ?                                      ; Variable to hold the size of the array
    arr DWORD 1024 dup(?)                          ; Array to hold the input elements (max 1024 elements)

.code

; ------------------------------------------------------------
; bubble_sort Procedure
; Sorts the array in ascending order using the Bubble Sort algorithm
; Parameters:
;   arr1 - pointer to the array to be sorted
;   num  - number of elements in the array
; ------------------------------------------------------------
bubble_sort proc arr1:ptr DWORD, num:DWORD
local temp:DWORD                      ; Local variable to store temporary value during swap

    ; ------ Print Original Array ------
    mov ecx,num                      ; Load the number of elements
    mov esi,arr1                     ; ESI = pointer to the start of the array
    mov edx,offset s3                ; Load offset for "Original array: " label
    call writestring                 ; Print "Original array: "
L5:
    mov al,09h                        ; Print tab space between elements
    call writechar
    mov eax,[esi]                     ; Load element from array
    call writedec                     ; Print the element
    add esi,4                         ; Move to next element (DWORD)
    loop L5                           ; Repeat for all elements
    call crlf                         ; New line after printing the array

    ; ------ Bubble Sort Algorithm ------
    mov ecx,num                      ; Load the number of elements
    mov esi,arr1                     ; ESI = pointer to start of the array
L3:
    push ecx                          ; Save ECX value (for outer loop)
    mov ecx,num                      ; Load the number of elements again for inner loop
    dec ecx                           ; Decrement ECX for inner loop iterations
L4:
    mov eax,[esi]                     ; Load current element in EAX
    mov ebx,[esi+4]                   ; Load next element in EBX
    cmp eax,ebx                       ; Compare current element with next element
    jna J1                            ; If current <= next, no swap needed
    mov [esi + 4],eax                 ; Swap elements (move current to next)
    mov [esi],ebx                     ; Move next to current
J1:
    add esi,4                         ; Move to next pair of elements
    loop L4                           ; Repeat inner loop
    pop ecx                           ; Restore ECX value for outer loop
    loop L3                           ; Repeat outer loop (sorting iterations)

    ; ------ Print Sorted Array ------
    mov ecx,num                      ; Load the number of elements
    mov esi,arr1                     ; ESI = pointer to the sorted array
    mov edx,offset s4                ; Load offset for "Sorted array: " label
    call writestring                 ; Print "Sorted array: "
L6:
    mov al,09h                        ; Print tab space between elements
    call writechar
    mov eax,[esi]                     ; Load element from array
    call writedec                     ; Print the element
    add esi,4                         ; Move to next element
    loop L6                           ; Repeat for all elements
    call crlf                         ; New line after printing the sorted array
    ret
bubble_sort endp

; ------------------------------------------------------------
; main Procedure
; Prompts user for the size of the array, reads array elements,
; calls bubble_sort to sort the array, and prints results
; ------------------------------------------------------------
main PROC
    mov edx, OFFSET s1               ; Prompt for array size
    call writestring
    call readint                     ; Read the size of the array
    mov N,eax                        ; Store the size of the array in N

    ; ------ Read Array Elements ------
    mov ecx, N                       ; Load number of elements into ECX
    mov esi, OFFSET arr              ; ESI = pointer to the array
    mov edx, OFFSET s2               ; Prompt to enter array elements
    call writestring
    call crlf
L1:
    call readint                     ; Read an element
    mov [esi], eax                   ; Store the element in the array
    add esi, 4                        ; Move to the next array element
    loop L1                           ; Repeat for all elements

    ; ------ Call Bubble Sort ------
    INVOKE bubble_sort, OFFSET arr, N  ; Call the bubble_sort procedure with the array and its size

    ; ------ Exit Program ------
    INVOKE ExitProcess, 0            ; Exit the program
main ENDP

end main
