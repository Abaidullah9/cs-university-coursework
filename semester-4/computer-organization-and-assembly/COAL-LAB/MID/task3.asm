include C:\Irvine\Irvine32.inc
.386
.model flat, stdcall
.stack 4096
ExitProcess PROTO, dwExitCode:DWORD
.data
    S1 Byte "Numbers of Positive Integers: ",0
    arr1 DWORD 1, 2, -3, -4, 5, -6, 7, 8, -9, 10
    count DWORD 0
.code
CountPositives PROC
    push ebp
    mov ebp, esp
    push esi
    push ecx

    mov esi, [ebp + 8] 
    mov ecx, [ebp + 12]
    mov eax, 0
    L1:
    mov ebx, [esi]
    cmp ebx, 0
    jle Next
    inc eax
    Next:
    add esi, TYPE arr1
    loop L1
    mov [count], eax
    pop ecx
    pop esi
    pop ebp
    ret
CountPositives ENDP

main PROC
    push OFFSET arr1
    push LENGTHOF arr1
    call CountPositives
    mov eax, OFFSET count
    mov edx, OFFSET S1
    call writestring
    call writeint


INVOKE ExitProcess, 0
main ENDP
END main
