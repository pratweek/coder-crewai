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
