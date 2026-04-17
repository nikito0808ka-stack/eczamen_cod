n = int(input("Число: "))
if n < 2: print("Не простое")
else:
    is_prime = all(n % i != 0 for i in range(2, int(n**0.5)+1))
    print("Простое" if is_prime else "Не простое")