# Comprehensive Notes on Floating-Point Processing in x86 Assembly

## Chapter Overview
This chapter covers floating-point binary representation, the Floating-Point Unit (FPU), and floating-point operations in x86 assembly language.

## Floating-Point Binary Representation

### IEEE Floating-Point Binary Reals
The IEEE standard defines three formats for floating-point numbers:

1. **Single Precision (32-bit)**
   - 1 sign bit
   - 8 exponent bits
   - 23 fractional bits (significand)
   - Approximate range: 2⁻¹²⁶ to 2¹²⁷
   - Also called "short real"

2. **Double Precision (64-bit)**
   - 1 sign bit
   - 11 exponent bits
   - 52 fractional bits
   - Larger range and precision than single precision

3. **Double Extended Precision (80-bit)**
   - 1 sign bit
   - 16 exponent bits
   - 63 fractional bits
   - Used internally by the FPU

### Components of a Floating-Point Number
- **Sign bit**: 1 = negative, 0 = positive
- **Exponent**: Stored in biased form (127 for single precision)
- **Significand (Mantissa)**: The fractional part after the binary point

**Example**: The decimal value 123.154 can be represented as:
(1 × 10²) + (2 × 10¹) + (3 × 10⁰) + (1 × 10⁻¹) + (5 × 10⁻²) + (4 × 10⁻³)

### Normalized Binary Floating-Point Numbers
A number is normalized when there is a single 1 to the left of the binary point. The FPU automatically normalizes numbers during operations.

**Example**:
- Unnormalized: 0.001101 × 2³
- Normalized: 1.101 × 2⁰ (shift binary point right 3 places, subtract 3 from exponent)

### Real-Number Encodings
- **Normalized finite numbers**: All valid floating-point values
- **Positive/Negative Infinity**: Result of overflow or division by zero
- **NaN (Not a Number)**: Result of invalid operations (e.g., √-1)

**Special Encodings (Single Precision)**:
- Zero: Exponent = 0, significand = 0
- Denormal numbers: Exponent = 0, significand ≠ 0
- Infinity: Exponent = all 1s, significand = 0
- NaN: Exponent = all 1s, significand ≠ 0

### Converting Between Decimal and Binary Floating-Point

**Decimal to Binary**:
1. Convert integer part to binary normally
2. Convert fractional part by multiplying by 2 and taking the integer parts
3. Combine and normalize

**Example**: Convert 10.75 to binary
1. 10 = 1010
2. 0.75 × 2 = 1.5 → 1
   0.5 × 2 = 1.0 → 1
   So 0.75 = .11
3. Combined: 1010.11
4. Normalized: 1.01011 × 2³
5. IEEE representation:
   - Sign: 0 (positive)
   - Exponent: 127 + 3 = 130 = 10000010
   - Significand: 01011000000000000000000
   Final: 0 10000010 01011000000000000000000

**Binary to Decimal**:
1. Extract sign (1 = negative)
2. Calculate exponent: subtract bias (127 for single precision)
3. Form significand with leading 1
4. Unnormalize by shifting binary point
5. Convert to decimal

**Example**: Convert 0 10000010 10110000000000000000000
1. Positive number
2. Exponent: 10000010 = 130 → 130-127 = 3
3. Significand: 1.1011
4. Unnormalized: 1101.1
5. Decimal: 8 + 4 + 1 + 0.5 = 13.5

## Floating-Point Unit (FPU)

### FPU Register Stack
The FPU contains:
- 8 80-bit registers (R0-R7) organized as a stack
- TOP pointer in status register indicates current top of stack
- Values are pushed onto and popped from the stack

**Example**:
```assembly
fld dword [real4]   ; Push single-precision value onto stack
fstp qword [real8]  ; Pop double-precision value to memory
```

### Special-Purpose Registers
1. **Opcode Register**: Stores last executed non-control instruction
2. **Control Register**: Controls precision and rounding
3. **Status Register**: Contains TOP pointer, condition codes, exceptions
4. **Tag Register**: Indicates content type of each register

### Rounding Modes
The FPU supports four rounding modes (set in control register):
1. **Round to nearest even (default)**
2. **Round down toward -∞**
3. **Round up toward +∞**
4. **Round toward zero (truncate)**

**Example**: Rounding 1.0111 with 3 fractional bits:
- Round up: 1.100
- Round down: 1.011
- Truncate: 1.011

## Floating-Point Instruction Set

### Instruction Format
- All FPU instructions begin with 'F'
- Second letter indicates data type:
  - B = BCD
  - I = Integer
  - No letter = Floating-point

**Examples**:
- FLD: Load floating-point
- FISTP: Store integer and pop
- FMUL: Multiply floating-point

### Operand Rules
- No immediate operands
- No general-purpose registers (EAX, EBX, etc.)
- Integers must be loaded and converted to floating-point
- For two-operand instructions, one must be an FPU register

### Data Movement Instructions

**Load Instructions**:
- `FLD`: Push floating-point value onto stack
- `FILD`: Push integer value and convert to floating-point
- `FBLD`: Push BCD value and convert to floating-point

**Example**:
```assembly
fld dword [real4]     ; Push single-precision
fild dword [intVal]   ; Push and convert integer
```

**Store Instructions**:
- `FST`: Copy top of stack to memory
- `FSTP`: Copy and pop stack
- `FIST`: Convert to integer and store
- `FBSTP`: Convert to BCD and store

**Example**:
```assembly
fst qword [real8]     ; Store double-precision
fistp word [intVal]   ; Store as integer and pop
```

### Arithmetic Instructions

**Addition**:
- `FADD`: Add source to destination
- `FADDP`: Add and pop stack
- `FIADD`: Add integer to floating-point

**Examples**:
```assembly
fadd                   ; ST(1) = ST(1) + ST(0), pop
fadd st(0), st(2)      ; ST(0) += ST(2)
fadd dword [real4]     ; ST(0) += [real4]
fiadd word [intVal]    ; ST(0) += integer
```

**Subtraction**:
- `FSUB`: Subtract source from destination
- `FSUBP`: Subtract and pop
- `FISUB`: Subtract integer from floating-point

**Examples**:
```assembly
fsub                   ; ST(1) = ST(1) - ST(0), pop
fsub st(0), st(2)      ; ST(0) -= ST(2)
fisub dword [intVal]   ; ST(0) -= integer
```

**Multiplication**:
- `FMUL`: Multiply source by destination
- `FMULP`: Multiply and pop
- `FIMUL`: Multiply by integer

**Examples**:
```assembly
fmul                   ; ST(1) = ST(1) * ST(0), pop
fmul st(0), st(3)      ; ST(0) *= ST(3)
fimul word [intVal]    ; ST(0) *= integer
```

**Division**:
- `FDIV`: Divide destination by source
- `FDIVP`: Divide and pop
- `FIDIV`: Divide by integer

**Examples**:
```assembly
fdiv                   ; ST(1) = ST(1)/ST(0), pop
fdiv st(0), st(2)      ; ST(0) /= ST(2)
fidiv dword [intVal]   ; ST(0) /= integer
```

### Comparison Instructions
- `FCOM`: Compare ST(0) with source
- `FCOMP`: Compare and pop
- `FICOM`: Compare with integer
- `FTST`: Compare ST(0) with 0.0

**Example**:
```assembly
fcom dword [real4]     ; Compare ST(0) with [real4]
fstsw ax               ; Store status word
sahf                   ; Load flags
ja greater             ; Jump if ST(0) > [real4]
```

### Transcendental Instructions
- `FSIN`: Sine of ST(0)
- `FCOS`: Cosine of ST(0)
- `FSINCOS`: Both sine and cosine
- `FPTAN`: Partial tangent
- `FPATAN`: Partial arctangent
- `F2XM1`: 2ˣ⁻¹
- `FYL2X`: y × log₂x
- `FYL2XP1`: y × log₂(x+1)

**Example**:
```assembly
fldpi                  ; Push π
fsin                   ; ST(0) = sin(π)
```

### Control Instructions
- `FINIT`: Initialize FPU
- `FCLEX`: Clear exceptions
- `FSTCW`: Store control word
- `FLDCW`: Load control word
- `FSTSW`: Store status word
- `FSTENV`: Store environment
- `FLDENV`: Load environment

## Practical Examples

### Example 1: Floating-Point Arithmetic
```assembly
.data
val1 REAL4 3.14
val2 REAL4 2.71
result REAL4 ?
.code
fld val1        ; ST(0) = 3.14
fld val2        ; ST(0) = 2.71, ST(1) = 3.14
fadd            ; ST(0) = 5.85
fstp result     ; Store and pop
```

### Example 2: Mixed-Mode Arithmetic
```assembly
.data
intVal DWORD 5
realVal REAL4 7.5
result REAL4 ?
.code
fild intVal     ; ST(0) = 5.0
fld realVal     ; ST(0) = 7.5, ST(1) = 5.0
fmul            ; ST(0) = 37.5
fstp result     ; Store and pop
```

### Example 3: Array Summation
```assembly
.data
array REAL4 1.1, 2.2, 3.3, 4.4, 5.5
count = ($ - array) / TYPE array
sum REAL4 ?
.code
mov ecx, count
mov esi, OFFSET array
fldz            ; ST(0) = 0.0 (initialize sum)
L1:
fadd REAL4 PTR [esi]  ; Add array element
add esi, TYPE REAL4
loop L1
fstp sum        ; Store final sum
```

## Exception Handling
The FPU can detect several exceptions:
1. Invalid operation (e.g., √-1)
2. Divide by zero
3. Denormal operand
4. Numeric overflow
5. Numeric underflow
6. Inexact result

**Handling Exceptions**:
```assembly
; Check for invalid operation
fstsw ax        ; Store status word
test ax, 1      ; Test invalid operation flag
jnz handle_error
```

## Optimization Tips
1. Minimize stack operations (pops/pushes)
2. Use the full 80-bit precision for intermediate results
3. Group similar operations together
4. Consider using SSE/AVX instructions for modern processors

## Key Concepts
1. The FPU uses a stack-based architecture with 8 registers
2. All floating-point values are converted to 80-bit extended precision internally
3. The IEEE standard defines binary formats for floating-point numbers
4. Special values (NaN, Infinity) help handle exceptional cases
5. Proper rounding is essential for accurate results
6. Mixed-mode arithmetic requires explicit conversion between integer and floating-point

These comprehensive notes cover all aspects of floating-point processing in x86 assembly language, including representation, the FPU architecture, instruction set, and practical examples.