

# 🔧 **Breakdown of Program Functionality**

---

### 🧠 **Objective**:

To determine the asymptotic time complexity Θ(f(n)) of recursive relations of the form:

* **Divide and conquer**:       `T(n) = aT(n/b) + f(n)`
* **Multiple subproblem sizes**:  `T(n) = a1T(n/b1) + a2T(n/b2) + f(n)`
* **Decreasing recurrence**:     `T(n) = aT(n - b) + f(n)`

Where `f(n) = n^k (log n)^p`.

---

### 1. 🔣 `divide_and_conquer(a, b, k, p)`

Handles recurrence: **T(n) = aT(n/b) + f(n)**

* Calculates `log_b(a)` which is used in the **Master Theorem** to compare with `k`.
* Applies Master Theorem cases:

  * If `k < log_b(a)`:                  **T(n) = Θ(n^log\_b(a))**
  * If `k == log_b(a)`:

    * If `p > -1`:                      **T(n) = Θ(n^k (log n)^{p+1})**
    * If `p == -1`:                     **T(n) = Θ(n^k log log n)**
  * If `k > log_b(a)`:                  **T(n) = Θ(n^k (log n)^p)**

---

### 2. 🔁 `multiple_sizes(a1, b1, a2, b2, k, p)`

Handles recurrence: **T(n) = a1T(n/b1) + a2T(n/b2) + f(n)**

* Calculates `log_{b1}(a1)` and `log_{b2}(a2)`
* Uses **generalized Master Theorem**: take the **dominant term** `d_log = max(log_{b1}(a1), log_{b2}(a2))`
* Then applies similar logic as in `divide_and_conquer`

---

### 3. 📉 `decreasing_recurrence(a, b, k, p)`

Handles recurrence: **T(n) = aT(n - b) + f(n)**

* Uses method for linear recurrences (non-divide and conquer):

  * If `k > 0` → `Θ(n^{k+1}(log n)^p)`
  * If `k == 0`:

    * If `p > -1`: `Θ(n (log n)^{p+1})`
    * If `p == -1`: `Θ(n log log n)`
    * Else: `Θ(n)`
  * If `k < 0`: likely logarithmic or constant complexity.

---

### 🎛️ `get_user_input()`

Handles user input in a loop:

* Prompts user to choose between:

  * **Divide and conquer**
  * **Multiple subproblem sizes**
  * **Decreasing recurrence**
* Then collects parameters like `a`, `b`, `k`, `p` accordingly
* Returns structured tuple to the main loop

---


