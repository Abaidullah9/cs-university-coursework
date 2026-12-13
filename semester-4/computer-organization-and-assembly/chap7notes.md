Here are examples for each of the key assembly instructions covered in the chapter:

---

### **1. Shift Instructions**  
#### **(a) SHL (Logical Left Shift)**
- **Operation**: Shifts bits left, fills LSB with `0`.  
- **Effect**: Equivalent to multiplying by `2ⁿ` (where `n` = shift count).  
- **Example**:  
  ```assembly
  mov dl, 5      ; DL = 00000101b (5)
  shl dl, 1      ; DL = 00001010b (10)  
  ```
  - **Result**: `5 << 1 = 10` (equivalent to `5 * 2`).

#### **(b) SHR (Logical Right Shift)**
- **Operation**: Shifts bits right, fills MSB with `0`.  
- **Effect**: Equivalent to dividing by `2ⁿ`.  
- **Example**:  
  ```assembly
  mov dl, 20     ; DL = 00010100b (20)
  shr dl, 2      ; DL = 00000101b (5)  
  ```
  - **Result**: `20 >> 2 = 5` (equivalent to `20 / 4`).

#### **(c) SAR (Arithmetic Right Shift)**
- **Operation**: Preserves sign bit when shifting right.  
- **Example**:  
  ```assembly
  mov dl, -8     ; DL = 11111000b (-8)
  sar dl, 1      ; DL = 11111100b (-4)  
  ```
  - **Result**: `-8 >> 1 = -4` (signed division by `2`).

---

### **2. Rotate Instructions**  
#### **(a) ROL (Rotate Left)**
- **Operation**: Left shift where MSB moves to LSB and Carry flag.  
- **Example**:  
  ```assembly
  mov al, 0x6B   ; AL = 01101011b (6Bh)
  rol al, 1      ; AL = 11010110b (D6h)  
  ```
  - **Result**: `6B` rotated left → `D6`.

#### **(b) ROR (Rotate Right)**
- **Operation**: Right shift where LSB moves to MSB and Carry flag.  
- **Example**:  
  ```assembly
  mov al, 0x6B   ; AL = 01101011b (6Bh)
  ror al, 1      ; AL = 10110101b (B5h)  
  ```
  - **Result**: `6B` rotated right → `B5`.

#### **(c) RCL (Rotate Left Through Carry)**
- **Operation**: Includes Carry flag in rotation.  
- **Example**:  
  ```assembly
  stc            ; Set Carry Flag (CF=1)
  mov al, 0x80   ; AL = 10000000b (80h)
  rcl al, 1      ; AL = 00000001b (01h), CF=1  
  ```
  - **Result**: `80` rotated left with CF → `01` (new CF = `1`).

#### **(d) RCR (Rotate Right Through Carry)**
- **Operation**: Includes Carry flag in rotation.  
- **Example**:  
  ```assembly
  clc            ; Clear Carry Flag (CF=0)
  mov al, 0x01   ; AL = 00000001b (01h)
  rcr al, 1      ; AL = 00000000b (00h), CF=1  
  ```
  - **Result**: `01` rotated right with CF → `00` (new CF = `1`).

---

### **3. Multiplication Instructions**  
#### **(a) MUL (Unsigned Multiply)**
- **Operation**: Multiplies `AL/AX/EAX` by operand.  
- **Example (16-bit)**:  
  ```assembly
  mov ax, 2000h  ; AX = 2000h
  mov bx, 100h   ; BX = 100h
  mul bx         ; DX:AX = 00200000h (2000h * 100h)  
  ```
  - **Result**: `DX:AX = 00200000h` (CF=1 because DX ≠ `0`).

#### **(b) IMUL (Signed Multiply)**
- **Operation**: Multiplies signed numbers.  
- **Example (32-bit)**:  
  ```assembly
  mov eax, 4823424   ; EAX = 4823424
  mov ebx, -423      ; EBX = -423
  imul ebx           ; EDX:EAX = FFFFFFFF86635D80h (-2,039,708,352)  
  ```
  - **Result**: `EDX:EAX` contains signed product.

---

### **4. Division Instructions**  
#### **(a) DIV (Unsigned Divide)**
- **Operation**: Divides `AX/DX:AX/EDX:EAX` by operand.  
- **Example (16-bit)**:  
  ```assembly
  mov dx, 0      ; Clear DX
  mov ax, 8003h  ; Dividend = 8003h
  mov bx, 100h   ; Divisor = 100h
  div bx         ; AX = 80h (quotient), DX = 03h (remainder)  
  ```
  - **Result**: `8003h / 100h = 80h` R `03h`.

#### **(b) IDIV (Signed Divide)**
- **Operation**: Divides signed numbers.  
- **Example (8-bit)**:  
  ```assembly
  mov al, -48    ; AL = -48
  cbw            ; Sign-extend AL to AX (AX = FFD0h)
  mov bl, 5      ; BL = 5
  idiv bl        ; AL = -9 (quotient), AH = -3 (remainder)  
  ```
  - **Result**: `-48 / 5 = -9` R `-3`.

---

### **5. Sign Extension Instructions**  
#### **(a) CBW (Convert Byte to Word)**
- **Example**:  
  ```assembly
  mov al, -5     ; AL = FBh (-5)
  cbw            ; AX = FFFBh (-5)  
  ```

#### **(b) CWD (Convert Word to Doubleword)**
- **Example**:  
  ```assembly
  mov ax, -1000  ; AX = FC18h (-1000)
  cwd            ; DX:AX = FFFFFC18h (-1000)  
  ```

#### **(c) CDQ (Convert Doubleword to Quadword)**
- **Example**:  
  ```assembly
  mov eax, -101  ; EAX = FFFFFF9Bh (-101)
  cdq            ; EDX:EAX = FFFFFFFFFFFFFF9Bh (-101)  
  ```

---

### **6. Application: Binary Multiplication**  
- **Example**: Multiply `AX` by `26` (16 + 8 + 2) using shifts and adds:  
  ```assembly
  mov ax, 10     ; AX = 10
  mov bx, ax     ; BX = 10
  shl ax, 4      ; AX = 160 (10 * 16)
  shl bx, 3      ; BX = 80 (10 * 8)
  add ax, bx     ; AX = 240 (160 + 80)
  shl bx, 1      ; BX = 20 (10 * 2)
  add ax, bx     ; AX = 260 (240 + 20)  
  ```
  - **Result**: `10 * 26 = 260`.

---

### **7. Application: Displaying Binary Bits**  
- **Example**: Convert `EAX` to a binary string:  
  ```assembly
  mov ecx, 32       ; 32 bits
  mov esi, buffer   ; Pointer to output string
  L1:
    shl eax, 1      ; Shift MSB into CF
    mov byte [esi], '0'
    jnc L2
    mov byte [esi], '1'
  L2:
    inc esi
    loop L1
  ```
  - **Result**: `buffer` contains binary representation of `EAX`.

---

### Key Takeaways:
- **Shifts**: Fast multiplication/division by powers of 2.
- **Rotates**: Useful for bit manipulation without loss.
- **MUL/IMUL**: Handle unsigned/signed multiplication.
- **DIV/IDIV**: Require proper setup (e.g., `DX=0` for 16-bit DIV).
- **Sign Extension**: Critical for signed operations (`CBW`, `CWD`, `CDQ`).  

These examples demonstrate core x86 arithmetic operations used in low-level programming.