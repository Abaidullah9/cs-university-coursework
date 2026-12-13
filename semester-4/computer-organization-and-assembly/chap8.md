# Comprehensive Notes on Advanced Procedures in Assembly Language

## Stack Frames

### Overview
A stack frame (or activation record) is a section of the stack set aside for:
- Procedure return address
- Passed parameters
- Saved registers
- Local variables

### Creation Steps:
1. Calling program pushes arguments on the stack
2. Calls the procedure (pushes return address)
3. Called procedure pushes EBP and sets EBP to ESP
4. Subtracts from ESP to make room for local variables

**Example Stack Frame Layout:**
```
[EBP+12]  - Parameter 2
[EBP+8]   - Parameter 1
[EBP+4]   - Return address
[EBP]     - Saved EBP
[EBP-4]   - Local variable 1
[EBP-8]   - Local variable 2
```

### Parameter Passing Methods

#### By Value:
```assembly
.data
val1 DWORD 5
val2 DWORD 6
.code
push val2      ; Push value
push val1      ; Push value
call AddTwo
```

#### By Reference:
```assembly
push OFFSET val2  ; Push address
push OFFSET val1  ; Push address
call SwapValues
```

### Array by Reference Example
```assembly
.data
count = 100
array WORD count DUP(?)
.code
push OFFSET array  ; Push array address
push COUNT         ; Push element count
call ArrayFill
```

## Local Variables

### Creating Local Variables
1. Subtract from ESP to make space
2. Access using negative offsets from EBP

**Example:**
```assembly
MySub PROC
    push ebp
    mov ebp, esp
    sub esp, 8       ; Create 2 DWORD locals
    mov [ebp-4], 10  ; Initialize first local
    mov [ebp-8], 20  ; Initialize second local
    ; ... procedure body ...
    mov esp, ebp     ; Remove locals
    pop ebp
    ret
MySub ENDP
```

### LOCAL Directive
Simplifies local variable creation:
```assembly
MySub PROC
    LOCAL var1:DWORD, var2:WORD, temp[20]:BYTE
    ; MASM generates:
    ; push ebp
    ; mov ebp,esp
    ; add esp,0FFFFFFF4h  ; add -12 to ESP
    ; ...
    ; mov esp,ebp
    ; pop ebp
    ret
MySub ENDP
```

## ENTER and LEAVE Instructions

### ENTER
Creates stack frame:
```assembly
MySub PROC
    enter 8,0  ; Equivalent to:
               ; push ebp
               ; mov ebp,esp
               ; sub esp,8
```

### LEAVE
Destroys stack frame:
```assembly
leave  ; Equivalent to:
       ; mov esp,ebp
       ; pop ebp
```

## Recursion

### Key Concepts:
- Procedure calls itself
- Each call gets its own stack frame
- Must have base case to terminate recursion

### Factorial Example
```assembly
Factorial PROC
    push ebp
    mov ebp, esp
    mov eax, [ebp+8]  ; Get n
    cmp eax, 0        ; Base case: n = 0
    ja L1
    mov eax, 1        ; Return 1
    jmp L2
L1:
    dec eax
    push eax          ; Factorial(n-1)
    call Factorial
    mov ebx, [ebp+8]  ; Get n
    mul ebx           ; eax = eax * ebx
L2:
    pop ebp
    ret 4             ; Clean up stack
Factorial ENDP
```

## INVOKE, ADDR, PROC, and PROTO

### INVOKE Directive
Simplifies procedure calls:
```assembly
INVOKE Sub1, byteVal, wordVal
INVOKE Sub2, ADDR byteVal
INVOKE Sub3, eax, (10 * 20)
```

### PROC with Parameters
```assembly
AddTwo PROC, val1:DWORD, val2:DWORD
    mov eax, val1
    add eax, val2
    ret
AddTwo ENDP
```

### PROTO Directive
Creates procedure prototypes:
```assembly
ArraySum PROTO, ptrArray:PTR DWORD, szArray:DWORD
```

## Multimodule Programs

### Advantages:
- Easier maintenance and debugging
- Faster assembly (only changed modules need reassembly)
- Logical encapsulation of related code

### Implementation Steps:
1. Create main module
2. Create separate modules for related procedures
3. Create include file with prototypes
4. Use INCLUDE directive in each module

**Example Structure:**
```
main.asm      - Main program
input.asm     - Input procedures
calc.asm      - Calculation procedures
output.asm    - Output procedures
sum.inc       - Include file with prototypes
```

### EXTERN Directive
Identifies external procedures:
```assembly
EXTERN sub1@0:PROC  ; For procedure with no parameters
EXTERN AddTwo@8:PROC  ; For procedure with 8 bytes of parameters
```

## Microsoft x64 Calling Convention

### Key Differences from x86:
- First four parameters in RCX, RDX, R8, R9
- Additional parameters pushed on stack
- Caller must align RSP to 16-byte boundary
- Caller removes parameters from stack
- Return value in RAX (if ≤ 64 bits)

## Practical Examples

### Example 1: Procedure with Parameters and Locals
```assembly
; Prototype in include file:
Calculate PROTO, x:DWORD, y:DWORD

; Implementation:
Calculate PROC, x:DWORD, y:DWORD
    LOCAL result:DWORD, temp:WORD
    mov eax, x
    add eax, y
    mov result, eax
    ; ... more calculations ...
    ret
Calculate ENDP

; Calling the procedure:
INVOKE Calculate, 10, 20
```

### Example 2: Recursive Sum Calculation
```assembly
CalcSum PROC
    ; Receives: ECX = count
    ; Returns: EAX = sum
    cmp ecx, 0        ; Check counter
    jz L2             ; Quit if zero
    add eax, ecx      ; Otherwise, add to sum
    dec ecx           ; Decrement counter
    call CalcSum      ; Recursive call
L2:
    ret
CalcSum ENDP
```

### Example 3: Array Processing Module
```assembly
; arrayproc.asm
INCLUDE sum.inc

ArraySum PROC, ptrArray:PTR DWORD, szArray:DWORD
    mov esi, ptrArray
    mov ecx, szArray
    mov eax, 0
L1:
    add eax, [esi]
    add esi, 4
    loop L1
    ret
ArraySum ENDP
```

These notes cover advanced procedure techniques in x86 assembly language, providing a foundation for writing modular, recursive, and efficient assembly programs.