INCLUDE C:\Irvine\Irvine32.inc
.386
.model flat, stdcall
.stack 4096
ExitProcess PROTO, dwExitCode:DWORD

.data
    message db 'Assalam-o-Alaikum from Pakistan!', '$'  ; Pakistani greeting

.code
main PROC
    ; Display string using INT 21h
    mov  ax, @data
    mov  ds, ax
    mov  ah, 09h
    mov  dx, OFFSET message
    int  21h

    call Crlf

    ; Exit program
    INVOKE ExitProcess, 0
main ENDP
END main