INCLUDE Irvine32.inc              ; Include macros and declarations for Irvine32 library
INCLUDELIB Irvine32.lib           ; Link Irvine32 library to access I/O functions

.386
.model flat, stdcall              ; Flat memory model and stdcall convention
.stack 4096                       ; Stack size = 4KB

ExitProcess PROTO, dwExitCode:DWORD ; Declare ExitProcess for program exit

.data
    s1 BYTE "Choose (1: C to F, 2: F to C): ", 0  ; Prompt for the user's choice (1 or 2)
    s2 BYTE "Enter temp: ", 0                      ; Prompt for the temperature input
    s3 BYTE "Converted temp = ", 0                 ; Label for displaying the result
    opt DWORD ?                                   ; Variable to store user's choice (1 or 2)
    t DWORD ?                                     ; Variable to store the entered temperature value

.code

; ------------------------------------------------------------
; c_to_f Procedure
; Converts temperature from Celsius to Fahrenheit
; Formula: F = (C * 9/5) + 32
; Parameters:
;   temp - The temperature in Celsius
; Returns:
;   EAX  - The converted temperature in Fahrenheit
; ------------------------------------------------------------
c_to_f PROC temp: DWORD
    LOCAL r: DWORD                        ; Local variable to store the result

    mov eax, temp                         ; Load the Celsius value into EAX
    mov ebx, 9                            ; Load 9 into EBX for multiplication
    mul ebx                               ; EAX = EAX * 9 (Celsius * 9)
    mov ebx, 5                            ; Load 5 into EBX for division
    div ebx                               ; EAX = EAX / 5 (Celsius * 9 / 5)
    add eax, 32                           ; Add 32 to the result (Celsius * 9/5 + 32)
    mov r, eax                            ; Store the result in r
    mov eax, r                            ; Move the result back into EAX for return
    ret
c_to_f ENDP

; ------------------------------------------------------------
; f_to_c Procedure
; Converts temperature from Fahrenheit to Celsius
; Formula: C = (F - 32) * 5/9
; Parameters:
;   temp - The temperature in Fahrenheit
; Returns:
;   EAX  - The converted temperature in Celsius
; ------------------------------------------------------------
f_to_c PROC temp: DWORD
    LOCAL r: DWORD                        ; Local variable to store the result

    mov eax, temp                         ; Load the Fahrenheit value into EAX
    sub eax, 32                           ; Subtract 32 from the Fahrenheit value (F - 32)
    mov ebx, 5                            ; Load 5 into EBX for multiplication
    mul ebx                               ; EAX = EAX * 5 (F - 32) * 5
    mov ebx, 9                            ; Load 9 into EBX for division
    div ebx                               ; EAX = EAX / 9 (F - 32) * 5 / 9
    mov r, eax                            ; Store the result in r
    mov eax, r                            ; Move the result back into EAX for return
    ret
f_to_c ENDP

; ------------------------------------------------------------
; main Procedure
; Displays the menu, prompts user for input, and calls
; the appropriate conversion function based on user's choice
; ------------------------------------------------------------
main PROC
    mov edx, OFFSET s1                    ; Display the prompt "Choose (1: C to F, 2: F to C)"
    call writestring
    call readint                          ; Read the user's choice (1 or 2)
    mov opt, eax                          ; Store the user's choice in opt

    mov edx, OFFSET s2                    ; Display the prompt "Enter temp: "
    call writestring
    call readint                          ; Read the temperature input
    mov t, eax                            ; Store the entered temperature in t

    cmp opt, 1                             ; Compare the choice with 1 (Celsius to Fahrenheit)
    je conv1                               ; If opt == 1, jump to conversion for Celsius to Fahrenheit
    cmp opt, 2                             ; Compare the choice with 2 (Fahrenheit to Celsius)
    je conv2                               ; If opt == 2, jump to conversion for Fahrenheit to Celsius
    jmp exit_prog                          ; If invalid option, jump to exit program

conv1:
    INVOKE c_to_f, t                       ; Call the c_to_f procedure to convert Celsius to Fahrenheit
    jmp show_res                           ; Jump to show the result

conv2:
    INVOKE f_to_c, t                       ; Call the f_to_c procedure to convert Fahrenheit to Celsius

show_res:
    call crlf                              ; Print a newline
    mov edx, OFFSET s3                     ; Print "Converted temp = "
    call writestring
    call writedec                          ; Display the converted temperature result
    call crlf                              ; Print a newline

exit_prog:
    INVOKE ExitProcess, 0                  ; Exit the program
main ENDP

end main
