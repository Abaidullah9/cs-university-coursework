# **Comprehensive Notes on Assembly Structures & Macros**  
*(Based on Irvine's "Assembly Language for x86 Processors, 7e")*  

---

## **1. Structures in Assembly**  
### **What is a Structure?**  
- A **logical template** for grouping variables of **different types** under one name.  
- Similar to `struct` in C/C++ or records in Pascal.  
- Used for:  
  - Organizing related data (e.g., screen coordinates, employee records).  
  - Passing multiple arguments to procedures efficiently.  

### **Defining a Structure**  
```asm
StructureName STRUCT  
    Field1 DataType DefaultValue   ; e.g., WORD ?  
    Field2 DataType DUP(InitialValue)  
StructureName ENDS  
```
**Examples:**  
```asm
; 1. COORD structure (X,Y coordinates)  
COORD STRUCT  
    X WORD ?      ; Default uninitialized  
    Y WORD 0      ; Default = 0  
COORD ENDS  

; 2. Employee record  
Employee STRUCT  
    IdNum BYTE "000000000"  ; Default ID  
    LastName BYTE 30 DUP(0) ; 30-byte string  
    Years WORD 0            ; Years employed  
    Salary DWORD 0          ; 4-byte salary  
Employee ENDS  
```

### **Declaring Structure Variables**  
```asm
.data  
Point1 COORD <5,10>      ; Explicit init (X=5, Y=10)  
Point2 COORD <>          ; Default values (X=?, Y=0)  
Emp1 Employee <"12345">  ; Partial init (only IdNum)  
Emp2 Employee <,,5>      ; Skip IdNum/LastName, set Years=5  
```

### **Accessing Structure Fields**  
- **Direct Access:**  
  ```asm
  mov ax, Point1.X       ; Load X-coordinate  
  mov Emp1.Years, 10     ; Set Years=10  
  ```
- **Pointer Access (using ESI/EDI):**  
  ```asm
  mov esi, OFFSET Emp1  
  mov ax, (Employee PTR [esi]).Years  ; Access via pointer  
  ```

### **Arrays of Structures**  
```asm
NumPoints = 10  
AllPoints COORD NumPoints DUP(<0,0>)  ; Array of 10 COORDs  
```

### **Nested Structures**  
*Omitted in original notes*  
```asm
Rectangle STRUCT  
    UpperLeft COORD <>  
    LowerRight COORD <>  
Rectangle ENDS  

.data  
Rect1 Rectangle <<1,1>, <10,10>>  
```

---

## **2. Macros in Assembly**  
### **What is a Macro?**  
- A **preprocessor directive** that substitutes a code block where invoked.  
- Unlike procedures, macros **expand inline** (no `call/ret` overhead).  

### **Defining a Macro**  
```asm
MacroName MACRO [param1, param2, ...]  
    ; Code  
ENDM  
```
**Examples:**  
```asm
; 1. Simple macro (no params)  
mNewLine MACRO  
    call Crlf  
ENDM  

; 2. Parameterized macro  
mPutChar MACRO char  
    push eax  
    mov al, char  
    call WriteChar  
    pop eax  
ENDM  
```

### **Invoking Macros**  
```asm
mNewLine            ; Expands to: call Crlf  
mPutChar 'A'        ; Expands to: push eax; mov al,'A'; call WriteChar; pop eax  
```

### **Advanced Macro Features**  
*Omitted in original notes*  
1. **Required Parameters** (`:REQ`):  
   ```asm
   mGotoXY MACRO X:REQ, Y:REQ  ; X and Y are mandatory  
       push edx  
       mov dl, X  
       mov dh, Y  
       call Gotoxy  
       pop edx  
   ENDM  
   ```
2. **Default Parameters**:  
   ```asm
   mPrint MACRO text, color=0Fh  
       push eax  
       mov eax, color  
       call SetTextColor  
       mWriteStr text  
       pop eax  
   ENDM  
   ```

### **Common Macro Examples**  
1. **mWriteStr** – Display a string:  
   ```asm
   mWriteStr MACRO buffer  
       push edx  
       mov edx, OFFSET buffer  
       call WriteString  
       pop edx  
   ENDM  
   ```
2. **mDumpMem** – Display memory:  
   ```asm
   mDumpMem MACRO address, count, size  
       push esi  
       push ecx  
       push ebx  
       mov esi, address  
       mov ecx, count  
       mov ebx, size  
       call DumpMem  
       pop ebx  
       pop ecx  
       pop esi  
   ENDM  
   ```

---

## **3. Conditional Assembly & Repeat Blocks**  
*Omitted in original notes*  

### **Conditional Directives**  
```asm
IF condition  
  ; Code if true  
ELSE  
  ; Code if false  
ENDIF  
```
**Example:**  
```asm
IF DebugMode == 1  
    mWriteStr "Debug: Start"  
ENDIF  
```

### **Repeat Blocks**  
```asm
REPEAT 5  
    mov [esi], 0  
    add esi, TYPE DWORD  
ENDM  
```

---

## **Key Differences: Structures vs. Macros**  
| Feature          | Structures                          | Macros                          |  
|------------------|-------------------------------------|---------------------------------|  
| **Purpose**      | Data organization                   | Code reuse                      |  
| **Memory**       | Allocates at runtime                | Expands at assembly time        |  
| **Overhead**     | None (data only)                    | Inline code (no call/ret)       |  

---

## **Common Pitfalls & Tips**  
✔ **Structures:**  
   - Use `TYPE StructureName` for size calculations.  
   - Initialize arrays with `DUP`.  

✔ **Macros:**  
   - Use `LOCAL` for labels to avoid duplication.  
   - Preserve registers (e.g., `push/pop`).  

---

## **Exam-Style Questions**  
1. Define a `Book` structure with `Title`, `Author`, and `Price` fields.  
2. Write a macro `mSwap` that exchanges two DWORD values.  
3. How would you access `Rect1.UpperLeft.Y` in nested structures?  

---

### **Final Summary**  
- **Structures** = Data templates (memory efficiency).  
- **Macros** = Code templates (avoid repetition).  
- **Conditional Assembly** = Dynamic code generation.  

Need clarification on any topic? Ask! 🚀