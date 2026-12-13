.386
.model flat, stdcall
.stack 4096
ExitProcess PROTO, ExitCode: WORD

.data
data word 60, 55, 45, 50, 40, 35, 25, 30, 10, 0
swap byte 0

.code
main PROC
start:
    mov ebx, 0
    mov eax, 0
    mov edx, 0
    mov [swap], 0

loop1:
    mov ax, [data+bx]
    cmp ax, [data+bx+2]
    jae noswap
    mov dx, [data+bx+2]
    mov [data+bx+2], ax
    mov [data+bx], dx
    mov [swap], 1

noswap:
    add bx, 2
    cmp bx, 18
    jne loop1

    cmp [swap], 1
    je start

    INVOKE ExitProcess, 0
main ENDP
end main