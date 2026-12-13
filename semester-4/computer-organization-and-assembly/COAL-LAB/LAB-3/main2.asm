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
    MOV ESI, OFFSET numbers   
    MOV ECX, LENGTHOF numbers 

L1:
    ADD AX, [ESI]  
    ADD ESI, 2      
    LOOP L1        

    MOVZX EAX, AX  
    MOV sum, EAX   

    INVOKE ExitProcess, 0  
main ENDP 
END main
