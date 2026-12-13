include C:\Irvine\Irvine32.inc
.386
.model flat, stdcall
.stack 4096
ExitProcess PROTO, dwExitCode:DWORD
.data
    S1 Byte "Sum of gaps is: ",0
    arr1 DWORD 0,2,5,9,10
    sizeofarray DWORD LENGTHOF arr1
    sum DWORD 0
.code
main PROC
    mov ecx, LENGTHOF arr1 - 1
    mov esi, OFFSET arr1
    mov eax,0
    L1:
    mov ebx,[esi + 4]
    sub ebx,[esi]
    add eax, ebx 
    add esi, 4
    loop L1
    mov sum,eax
    mov edx,OFFSET S1
    call writestring
    mov eax,sum
    call writedec

INVOKE ExitProcess, 0
main ENDP
END main
