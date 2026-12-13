; -------------------------------
; Sample MASM32 Console Program
; -------------------------------

.386                 ; Enable 80386 instruction set
.model flat, stdcall ; Flat memory model & stdcall calling convention
option casemap:none ; Case sensitive

include \masm32\include\windows.inc
include \masm32\include\kernel32.inc
includelib \masm32\lib\kernel32.lib

include \masm32\include\masm32.inc
includelib \masm32\lib\masm32.lib

.data
    message db "Hello from MASM!", 0

.code

start:
    invoke StdOut, addr message   ; Print message to console
    invoke ExitProcess, 0         ; Exit the program

end start
