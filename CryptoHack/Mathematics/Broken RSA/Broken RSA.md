## Broken RSA solution

Allegedly the RSA implementation is wrong according to the person sending us a message so the first thing I have checked was - is $n$ a prime number (in proper RSA it should not be).

```
print(isprime(n))
True
```

In this case d cannot be calculated, because it does not exist.
$d$ exists only when:
$$\gcd(e, φ(n)) = 1$$

 Since $n$ is prime, $\varphi(n) = n − 1$. Because $n$ is an odd prime, $n − 1$ is even, and $e = 16$ is even too. Both are divisible by 2, so $\gcd(16, n − 1) \geq 2$ and $d$ does not exist.

That is why we use modular square roots instead. The ciphertext is just the flag raised to the power of 16 modulo $n$. Since $16 = 2^4$, we take the square root four times, tracking both roots (negative and positive) every time. In the end we search for a known flag format instead of printing every element.

**Python [script](script.py) for this challenge is in the same folder as this file.**