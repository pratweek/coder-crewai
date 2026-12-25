To calculate the first 1,000,000 terms of the Leibniz series multiplied by 4, I created a Python script named `leibniz.py`. The script iterates 1,000,000 times, applying the formula for the Leibniz series:
$\sum_{i=0}^{n-1} (-1)^i \frac{1}{2i+1}$

After calculating the sum, the result was multiplied by 4.

**Script Content:**
```python
def calculate_leibniz_series(n_terms):
    total = 0.0
    for i in range(n_terms):
        # The series is 1 - 1/3 + 1/5 - 1/7 + ...
        # The general term is (-1)^i / (2*i + 1)
        term = ((-1) ** i) / (2 * i + 1)
        total += term
    return total * 4

n = 1000000
result = calculate_leibniz_series(n)
print(f"The result after {n} terms is: {result}")
```

**Final Result:**
The result after 1000000 terms is: 3.1415916535897743