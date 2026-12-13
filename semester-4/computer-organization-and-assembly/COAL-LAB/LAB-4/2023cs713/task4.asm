.386
.model flat, stdcall
.stack 4096
ExitProcess PROTO, ExitCode: WORD

.data
array word 12, 45, 7, 23, 56, 89, 34, 67, 3, 98
smallest word ?

.code
main PROC
    mov ebx, 0
    mov ax, [array+ebx]
    mov [smallest], ax

find_smallest:
    add ebx, 2
    cmp ebx, 20
    je done

    mov ax, [array+ebx]
    cmp ax, [smallest]
    jae find_smallest
    mov [smallest], ax
    jmp find_smallest

done:
    INVOKE ExitProcess, 0
main ENDP
end main