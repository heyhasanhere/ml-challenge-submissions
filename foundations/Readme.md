## NumPy: Exponentials and Logarithms

### Natural exponential/log
| Operation | Function |
|---|---|
| `e^x` | `np.exp(x)` |
| `ln(x)` | `np.log(x)` |

### Other exponentials
| Operation | Function |
|---|---|
| `2^x` | `np.exp2(x)` |
| `a^b` | `np.power(a, b)` |

**Note:** `np.power(a, b)` is *not* the same as `a ** b` unless both `a` and `b` are NumPy arrays.
- Plain Python lists: `a ** b` raises a `TypeError` (not element-wise).
- To get element-wise behavior, define arrays with `np.array([...])` instead of plain lists.

```python
a = np.array([1, 2, 3])
b = np.array([2, 2, 2])
a ** b   # array([1, 4, 9])  -- element-wise
```

### Precision issue: `e^x - 1`

When `x` is very small (e.g. `1e-10`):

```python
np.exp(x) - 1   # inaccurate
```

**Why:** when `x` is small, `e^x` is very close to `1`. Floats store a limited number of significant digits. Most of those digits get "used up" representing the matching `1.000...` part, leaving few accurate digits for the meaningful difference. Subtracting two nearly-equal numbers cancels out the matching part and exposes this rounding error — a problem called **catastrophic cancellation**.

**Solution:**
```python
np.expm1(x)   # e^x - 1, computed precisely
```

### Other logarithms
| Operation | Function |
|---|---|
| `log2(x)` | `np.log2(x)` |
| `log10(x)` | `np.log10(x)` |
| `log(1 + x)` | `np.log1p(x)` |

Same precision issue applies to `np.log(1 + x)` when `x` is small — use `np.log1p(x)` instead.

---
---

## Gradient Descent

### What is Gradient Descent
Gradient is **rate of change**.

Gradient descent is **descending along the rate of change**.

In order to know the direction and rate of change of a function, we do partial derivatives.

    f(x) = x^2

    f'(x) = 2x
---

    f(x) = 3 x^2 y + 5 y^3

        f'(x) = (3 . 2x . y + 0), (3x^2 . 1 + 5 . 3 . y^2 )
    =>  f'(x) = 6xy, 3x^2 + 15y^2

---

### Gradient Descent Code
```
# for function: f(x) = x^2

def get_minimizer(self, init:int, iterations:int, learning_rate:float) -> float:
    x = init
    for i in range(itetations):
        # f(x) = x^2
        derivative = 2*x
        # update the x
        x = x - learning_rate * derivative
    return round(x,5)
```

---
---
