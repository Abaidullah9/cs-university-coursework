INCLUDE Irvine32.inc              ; Include macros and declarations
INCLUDELIB Irvine32.lib           ; Link Irvine32 library

.386
.model flat, stdcall              ; Flat memory model and stdcall convention
.stack 4096                       ; Stack size = 4KB

ExitProcess PROTO, dwExitCode:DWORD ; Declare ExitProcess for program exit

.data
    s1 byte "Enter n for two NxN matrices: ", 0
    s2 byte "Enter elements of first matrix: ", 0
    s3 byte "Enter elements of second matrix: ", 0
    s4 byte "First matrix: ", 0
    s5 byte "Second matrix: ", 0
    s6 byte "Sum matrix: ", 0

    N DWORD ?                     ; Holds total number of elements (n * n)
    M1 DWORD 1024 dup(?)          ; First matrix (max 32x32)
    M2 DWORD 1024 dup(?)          ; Second matrix
    M3 DWORD 1024 dup(?)          ; Sum matrix (result)

.code

; ------------------------------------------------------------
; Matrix_addition Procedure
; Adds two matrices element-wise and displays all matrices
; Parameters:
;   Mat1 - pointer to first matrix
;   Mat2 - pointer to second matrix
;   num  - number of elements (N*N)
; ------------------------------------------------------------
Matrix_addition PROC Mat1:ptr DWORD, Mat2:ptr DWORD, num:DWORD
LOCAL sum[1024]:DWORD            ; Local array to store the result

    ; ------ Matrix addition logic ------
    mov ecx,num                  ; Number of elements
    mov esi,Mat1                 ; ESI = address of first matrix
    mov edi,Mat2                 ; EDI = address of second matrix
    lea edx,sum                  ; EDX = address of result array (local sum)

L3:
    mov eax,[esi]                ; Load element from M1
    add eax,[edi]                ; Add corresponding element from M2
    mov [edx],eax                ; Store sum in local array
    add esi,4                    ; Move to next DWORD
    add edi,4
    add edx,4
    loop L3

    ; ------ Print First Matrix ------
    mov ecx,num
    mov esi,Mat1
    mov edx,offset s4
    call writestring             ; Print "First matrix:"
L4:
    mov al,09h                   ; Print tab space
    call writechar
    mov eax,[esi]                ; Print each element
    call writedec
    add esi,4
    loop L4
    call crlf                    ; New line

    ; ------ Print Second Matrix ------
    mov ecx,num
    mov esi,Mat2
    mov edx,offset s5
    call writestring             ; Print "Second matrix:"
L5:
    mov al,09h
    call writechar
    mov eax,[esi]
    call writedec
    add esi,4
    loop L5
    call crlf

    ; ------ Print Sum Matrix ------
    mov ecx,num
    lea esi,sum
    mov edx,offset s6
    call writestring             ; Print "Sum matrix:"
L6:
    mov al,09h
    call writechar
    mov eax,[esi]
    call writedec
    add esi,4
    loop L6
    call crlf

    ret
Matrix_addition ENDP

; ------------------------------------------------------------
; main Procedure
; Reads NxN matrix input from user, stores in M1 and M2
; Calls Matrix_addition to perform the addition
; ------------------------------------------------------------
main PROC
    mov edx, OFFSET s1
    call writestring             ; Prompt user for N
    call readint                 ; Read N
    mul eax                      ; Compute total elements: N * N
    mov N,eax                    ; Store in N

    ; ------ Read First Matrix ------
    mov ecx, N                   ; Number of elements
    mov esi, OFFSET M1           ; Store at address of M1
    mov edx, OFFSET s2
    call writestring
    call crlf
L1:
    call readint                 ; Read one element
    mov [esi], eax               ; Store in M1
    add esi, 4                   ; Move to next DWORD
    loop L1

    ; ------ Read Second Matrix ------
    mov ecx, N
    mov esi, OFFSET M2
    mov edx, OFFSET s3
    call writestring
    call crlf
L2:
    call readint                 ; Read one element
    mov [esi], eax               ; Store in M2
    add esi, 4
    loop L2

    ; ------ Call Matrix_addition ------
    INVOKE Matrix_addition, OFFSET M1, OFFSET M2, N

    ; ------ Exit Program ------
    INVOKE ExitProcess, 0
main ENDP

end main
