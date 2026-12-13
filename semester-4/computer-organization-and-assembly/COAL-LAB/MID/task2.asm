include C:\Irvine\Irvine32.inc
.386
.model flat, stdcall
.stack 4096
ExitProcess PROTO, dwExitCode:DWORD
.data
    S1 Byte "Reversed array : ",0
    S2 Byte "  ",0
    arr1 DWORD 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
.code
main PROC
    mov ecx, LENGTHOF arr1 / 2 
    mov esi, OFFSET arr1
    mov edi, OFFSET arr1 + (LENGTHOF arr1 - 1) * TYPE arr1
    L1:
    mov eax, [esi]
    mov ebx, [edi]
    mov [esi], ebx
    mov [edi], eax
    add esi, TYPE arr1
    sub edi, TYPE arr1
    loop L1
    mov edx, OFFSET S1
    call writestring
    mov ecx, LENGTHOF arr1
    mov esi, OFFSET arr1
    mov edx, OFFSET S2
    L2:
    mov eax, [esi]
    call writedec
    call writestring
    add esi, TYPE arr1
    loop L2

INVOKE ExitProcess, 0
main ENDP
END main
