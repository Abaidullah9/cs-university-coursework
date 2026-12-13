include C:\Irvine\Irvine32.inc
.386
.model flat, stdcall
.stack 4096
ExitProcess PROTO, dwExitCode:DWORD
.data
    S1 Byte "Sum in Range is: ",0
    arr1 DWORD 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
    sum DWORD 0
.code
SumInRange PROC
    push ebp
    mov ebp, esp
    push esi
    push ecx
    push ebx

    mov esi, [ebp + 8] 
    mov ecx, [ebp + 12] 
    mov ebx, [ebp + 16] 
    mov edx, [ebp + 20] 
    mov eax, 0 

    L1:
    mov edi, [esi]
    cmp edi, ebx
    jl Next
    cmp edi, edx
    jg Next
    add eax, edi
    Next:
    add esi, 4 
    loop L1

    pop ebx
    pop ecx
    pop esi
    pop ebp
    ret 16
SumInRange ENDP

main PROC
    push OFFSET arr1
    push LENGTHOF arr1
    push 4 
    push 7 
    call SumInRange
    ;mov sum, eax 
    call writeint

    mov edx, OFFSET S1
    call writestring
    mov eax, sum
    call writeint
    call crlf

    push OFFSET arr1
    push LENGTHOF arr1
    push 1 
    push 10 
    call SumInRange
    mov sum, eax 

    mov edx, OFFSET S1
    call writestring
    mov eax, sum
    call writeint

    INVOKE ExitProcess, 0
main ENDP
END main