# Comprehensive Notes on Strings and Arrays in Assembly Language

## String Primitive Instructions

### Overview
String primitive instructions in x86 assembly language are optimized for handling sequences of bytes, words, or doublewords in memory. These instructions automatically increment or decrement pointer registers (ESI and EDI) after each operation.

### Direction Flag (DF)
- Controls whether ESI/EDI are incremented or decremented
- CLD (Clear Direction Flag): Increment pointers (forward direction)
- STD (Set Direction Flag): Decrement pointers (backward direction)

### Common String Instructions

#### MOVSB/MOVSW/MOVSD
- Copies data from memory at ESI to memory at EDI
- Automatically updates pointers:
  - MOVSB: ±1 byte
  - MOVSW: ±2 bytes
  - MOVSD: ±4 bytes

**Example: Copy 20 doublewords**
```assembly
.data
source DWORD 20 DUP(?)
target DWORD 20 DUP(?)
.code
cld                     ; forward direction
mov ecx, LENGTHOF source
mov esi, OFFSET source
mov edi, OFFSET target
rep movsd               ; repeat copy ECX times
```

#### CMPSB/CMPSW/CMPSD
- Compares memory at ESI with memory at EDI
- Sets flags like CMP instruction
- Common repeat prefixes:
  - REPE/REPZ: Repeat while equal/zero
  - REPNE/REPNZ: Repeat while not equal/zero

**Example: Compare two strings**
```assembly
.data
source BYTE "MARTIN",0
dest BYTE "MARTINEZ",0
.code
cld
mov esi, OFFSET source
mov edi, OFFSET dest
mov ecx, LENGTHOF source
repe cmpsb              ; compare while equal
jb source_smaller       ; jump if source is smaller
```

#### SCASB/SCASW/SCASD
- Compares AL/AX/EAX with memory at EDI
- Useful for searching arrays/strings

**Example: Search for 'F' in a string**
```assembly
.data
alpha BYTE "ABCDEFGH",0
.code
mov edi, OFFSET alpha
mov al,'F'              ; search for 'F'
mov ecx, LENGTHOF alpha
cld
repne scasb             ; repeat while not equal
jnz not_found           ; jump if not found
dec edi                 ; EDI points to 'F'
```

#### STOSB/STOSW/STOSD
- Stores AL/AX/EAX into memory at EDI
- Often used with REP to initialize arrays

**Example: Fill array with 0FFh**
```assembly
.data
Count = 100
string1 BYTE Count DUP(?)
.code
mov edi, OFFSET string1
mov al,0FFh
mov ecx,Count
cld
rep stosb               ; fill array with 0FFh
```

#### LODSB/LODSW/LODSD
- Loads from memory at ESI into AL/AX/EAX
- Often used in loops for processing arrays

**Example: Display array elements**
```assembly
.data
array BYTE 1,2,3,4,5,6,7,8,9
.code
mov esi, OFFSET array
mov ecx, LENGTHOF array
cld
L1: lodsb               ; load byte into AL
    or al,30h           ; convert to ASCII
    call WriteChar      ; display it
    loop L1
```

## Selected String Procedures

### Common Procedures in Irvine32 Library

#### Str_compare
- Compares two null-terminated strings
- Sets flags similar to CMP instruction

**Prototype:**
```assembly
Str_compare PROTO,
    string1:PTR BYTE,    ; pointer to string
    string2:PTR BYTE     ; pointer to string
```

#### Str_length
- Returns length of null-terminated string in EAX

**Example:**
```assembly
.data
myString BYTE "abcdefg",0
.code
INVOKE Str_length, ADDR myString  ; EAX = 7
```

#### Str_copy
- Copies a null-terminated string

**Prototype:**
```assembly
Str_copy PROTO,
    source:PTR BYTE,     ; source string
    target:PTR BYTE      ; target buffer
```

#### Str_trim
- Removes trailing occurrences of a character

**Example:**
```assembly
.data
myString BYTE "Hello###",0
.code
INVOKE Str_trim, ADDR myString, '#'
; myString becomes "Hello"
```

#### Str_ucase
- Converts string to uppercase

**Example:**
```assembly
.data
myString BYTE "Hello",0
.code
INVOKE Str_ucase, ADDR myString
; myString becomes "HELLO"
```

## Array Processing

### One-Dimensional Arrays

**Example: Multiply array elements by constant**
```assembly
.data
array DWORD 1,2,3,4,5,6,7,8,9,10
multiplier DWORD 10
.code
mov esi, OFFSET array
mov ecx, LENGTHOF array
L1: mov eax,[esi]        ; get array element
    mul multiplier       ; multiply by 10
    mov [esi],eax        ; store result
    add esi,TYPE array   ; next element
    loop L1
```

### Two-Dimensional Arrays
- Typically implemented using row-major order
- Element address calculation:
  - Base + (rowIndex * rowSize + colIndex) * elementSize

## Searching and Sorting Algorithms

### Bubble Sort
- Simple O(n²) sorting algorithm for small arrays

**Implementation:**
```assembly
BubbleSort PROC USES eax ecx esi,
    pArray:PTR DWORD,    ; pointer to array
    Count:DWORD          ; array size
    
    mov ecx,Count
    dec ecx              ; outer loop counter
L1: push ecx             ; save outer loop count
    mov esi,pArray       ; point to first value
L2: mov eax,[esi]        ; get array value
    cmp [esi+4],eax      ; compare pair
    jge L3               ; skip if ordered
    xchg eax,[esi+4]     ; exchange the pair
    mov [esi],eax
L3: add esi,4            ; move both pointers
    loop L2              ; inner loop
    pop ecx              ; outer loop count
    loop L1              ; repeat outer loop
    ret
BubbleSort ENDP
```

### Binary Search
- Efficient O(log n) search for sorted arrays

**Implementation:**
```assembly
BinarySearch PROC USES ebx edx esi edi,
    pArray:PTR DWORD,    ; pointer to array
    Count:DWORD,         ; array size
    searchVal:DWORD      ; search value
    
    mov ebx,pArray       ; EBX = array pointer
    mov edi,searchVal    ; EDI = search value
    mov first,0          ; first = 0
    mov eax,Count
    dec eax
    mov last,eax         ; last = count-1
L1: mov eax,first
    cmp eax,last
    jg L5                ; exit if first > last
    
    ; mid = (last + first) / 2
    mov eax,last
    add eax,first
    shr eax,1            ; divide by 2
    mov mid,eax
    
    ; EDX = values[mid]
    mov esi,mid
    shl esi,2            ; scale by 4 (DWORD)
    mov edx,[ebx+esi]    ; EDX = array[mid]
    
    cmp edx,edi
    jge L2
    ; if (EDX < searchVal)
    mov eax,mid
    inc eax
    mov first,eax        ; first = mid + 1
    jmp L4
L2: cmp edx,edi
    jle L3
    ; if (EDX > searchVal)
    mov eax,mid
    dec eax
    mov last,eax         ; last = mid - 1
    jmp L4
L3: mov eax,mid         ; return mid (found)
    jmp L6
L4: jmp L1              ; continue loop
L5: mov eax,-1          ; not found
L6: ret
BinarySearch ENDP
```

## Practical Examples

### Example 1: Delete First Array Element
```assembly
.data
array DWORD 1,1,2,3,4,5,6,7,8,9,10
.code  
cld
mov ecx,(LENGTHOF array) - 1  ; elements to move
mov esi,OFFSET array+4        ; source (2nd element)
mov edi,OFFSET array          ; destination (1st element)
rep movsd                     ; shift elements left
```

### Example 2: Convert Unpacked BCD to ASCII
```assembly
.data
array BYTE 1,2,3,4,5,6,7,8,9
dest BYTE (LENGTHOF array) DUP(?)
.code
mov esi,OFFSET array
mov edi,OFFSET dest
mov ecx,LENGTHOF array
cld
L1: lodsb                   ; load BCD digit
    or al,30h               ; convert to ASCII
    stosb                   ; store in destination
    loop L1
```

These notes cover the essential string and array operations in x86 assembly language, providing a solid foundation for working with data structures in low-level programming.