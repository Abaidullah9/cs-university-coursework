.386
.model flat, stdcall
.stack 4096
ExitProcess PROTO, ExitCode: WORD

.data
array word 12, 45, 7, 23, 56, 89, 34, 67, 3, 98
largest word ?

.code
main PROC
    mov ebx, 0
    mov ax, [array+ebx]
    mov [largest], ax

find_largest:
    add ebx, 2
    cmp ebx, 20
    je done

    mov ax, [array+ebx]
    cmp ax, [largest]
    jbe find_largest
    mov [largest], ax
    jmp find_largest

done:
    INVOKE ExitProcess, 0
main ENDP
end main