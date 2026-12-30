# __Worked Examples in the Dual-Quaternion Algebra__

## Introduction

Every number in this article is kept. The examples fix the arithmetic of the algebra and the tests for invertibility and zero divisors.

## Products and Inverses

**Example 1 (a product).** Let $p=1+e_1+\varepsilon(2+e_2)$ and $q=e_1+\varepsilon(1-e_1)$. Then
$$
pq=(1+e_1)e_1+\varepsilon\bigl((1+e_1)(1-e_1)+(2+e_2)e_1\bigr).
$$
The primary part is $(1+e_1)e_1=e_1+e_1^2=e_1-1$. The dual part is
$$
(1+e_1)(1-e_1)+(2+e_2)e_1=(1-1)+(2e_1+e_2e_1)=2e_1+e_3,
$$
using $e_1^2=e_2^2=-1$ and $e_2e_1=-e_3$. Hence
$$
pq=(e_1-1)+\varepsilon(2e_1+e_3).
$$

**Example 2 (a unit).** Let $q=\cos\tfrac\theta2+\sin\tfrac\theta2\,e_3+\varepsilon\tfrac d2(\cos\tfrac\theta2+\sin\tfrac\theta2\,e_3)e_3$ with $d\in\mathbb{R}$. Its primary part $q_0=\cos\tfrac\theta2+\sin\tfrac\theta2e_3$ has norm $1$, and its dual part $q_1=\tfrac d2 q_0e_3$ satisfies
$$
B(q_0,q_1)=\operatorname{Sc}(\bar q_0 q_1)=\tfrac d2\operatorname{Sc}(\bar q_0 q_0 e_3)=\tfrac d2\operatorname{Sc}(e_3)=0,
$$
so $q$ is a unit dual quaternion; it represents the translation $d$ along the axis $e_3$ together with the rotation by $\theta$.

**Example 3 (the inverse).** Let $q=q_0+\varepsilon q_1$ with $q_0=1+e_1$ and $q_1=e_2$. Then $\langle q_0\rangle=1^2+1^2=2$, and
$$
q^{-1}=q_0^{-1}-\varepsilon q_0^{-1}q_1q_0^{-1},
\qquad
q_0^{-1}=\frac{1-e_1}{2}.
$$
The dual part is
$$
-\frac{1-e_1}{2}\,e_2\,\frac{1-e_1}{2}
=-\frac14(1-e_1)e_2(1-e_1)
=-\frac14(e_2-e_3)(1-e_1)
=-\frac14(e_2-e_3-e_2e_1+e_3e_1).
$$
Using $e_2e_1=-e_3$ and $e_3e_1=e_2$, the bracket is $e_2-e_3+e_3+e_2=2e_2$, so the dual part is $-\tfrac12e_2$. Hence
$$
q^{-1}=\frac{1-e_1}{2}-\varepsilon\frac{e_2}{2}.
$$
Check: $(1+e_1+\varepsilon e_2)(\tfrac{1-e_1}{2}-\varepsilon\tfrac{e_2}{2})=(1+e_1)\tfrac{1-e_1}{2}+\varepsilon\bigl(-(1+e_1)\tfrac{e_2}{2}+e_2\tfrac{1-e_1}{2}\bigr)$. The primary part is $\tfrac{1-1}{2}=1$. The dual part is $-\tfrac12(e_2+e_1e_2)+\tfrac12(e_2-e_2e_1)=-\tfrac12(e_2+e_3)+\tfrac12(e_2+e_3)=0$. The check holds.

## Zero Divisors

**Example 4 (a zero divisor).** The element $\varepsilon e_1$ is nonzero and $(\varepsilon e_1)^2=0$, so it is a zero divisor. More generally every element $\varepsilon q_1$ is a zero divisor, because $(\varepsilon q_1)(\varepsilon p_1)=0$ for every $p_1$.

**Example 5 (non-invertibility).** Let $q=\varepsilon(1+e_1)$. Its primary part is zero, so $q$ is not invertible and is a zero divisor; its annihilator contains every element of $\varepsilon\mathbb{H}$.

## Summary

The product $pq=p_0q_0+\varepsilon(p_0q_1+p_1q_0)$ is illustrated by $(1+e_1+\varepsilon(2+e_2))(e_1+\varepsilon(1-e_1))=(e_1-1)+\varepsilon(2e_1+e_3)$. A unit dual quaternion has $\langle q_0\rangle=1$ and $B(q_0,q_1)=0$. The inverse of $1+e_1+\varepsilon e_2$ is $\tfrac{1-e_1}{2}-\varepsilon\tfrac{e_2}{2}$, verified by multiplication. The elements $\varepsilon q_1$ are the nonzero zero divisors of the radical.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $p,q$ | Dual quaternions |
| $\langle q_0\rangle$ | Quaternion norm |
| $B(p,q)$ | Quaternion inner product, $\operatorname{Sc}(\bar p q)$ |
| $\varepsilon$ | Dual unit, $\varepsilon^2=0$ |

## Further Reading

- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
- Ladislav Kavan, Steven Collins, Jiří Žára and Carol O'Sullivan, *Dual quaternions for rigid transformation blending* (2006).
