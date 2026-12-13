.386 
.model flat,stdcall 
.stack 4096 
ExitProcess PROTO, dwExitCode:DWORD 

.data 
    numbers WORD 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25 
    sum DWORD 0  

.code 
main PROC 
    MOV EAX, 0                

    ADD AX, numbers[0]  
    ADD AX, numbers[2]  
    ADD AX, numbers[4]  
    ADD AX, numbers[6]  
    ADD AX, numbers[8]  
    ADD AX, numbers[10]  
    ADD AX, numbers[12]  
    ADD AX, numbers[14]  
    ADD AX, numbers[16]  
    ADD AX, numbers[18]  
    ADD AX, numbers[20]  
    ADD AX, numbers[22]  
    ADD AX, numbers[24]  
    ADD AX, numbers[26]  
    ADD AX, numbers[28]  
    ADD AX, numbers[30]  
    ADD AX, numbers[32]  
    ADD AX, numbers[34]  
    ADD AX, numbers[36]  
    ADD AX, numbers[38]  
    ADD AX, numbers[40]  
    ADD AX, numbers[42]  
    ADD AX, numbers[44]  
    ADD AX, numbers[46]  
    ADD AX, numbers[48]  

    MOVZX EAX, AX  
    MOV sum, EAX   

    INVOKE ExitProcess, 0  
main ENDP 
END main
