# __Dual-Quaternion Spectral Theory__

## Introduction

The spectrum of a dual quaternion is the set of dual scalars $\lambda$ for which $q-\lambda$ is not invertible. Because invertibility depends only on the primary part and the quaternion algebra is a division algebra, the spectrum is empty for a non-scalar primary part and a line in the dual numbers for a scalar primary part. The complex eigenvalues of the primary part are a separate notion and are recorded at the end.

## The Right Spectrum over the Dual Scalars

**Definition.** The **spectrum** of $q=q_0+\varepsilon q_1$ over $\mathbb{C}_{\mathrm{dln}}$ is
$$
\sigma(q)=\{\lambda=\lambda_0+\varepsilon\lambda_1\in\mathbb{C}_{\mathrm{dln}}:\ \lambda_0,\lambda_1\in\mathbb{R},\ q-\lambda\text{ is not invertible}\}.
$$

**Theorem.** Let $q=q_0+\varepsilon q_1$.
- If $q_0$ is not a real scalar, then $\sigma(q)=\varnothing$.
- If $q_0=a1$ with $a\in\mathbb{R}$, then
$$
\sigma(q)=\{a+\varepsilon\lambda_1:\lambda_1\in\mathbb{R}\},
$$
a real line in $\mathbb{C}_{\mathrm{dln}}$.

*Proof.* By the invertibility criterion, $q-\lambda$ is non-invertible exactly when $q_0-\lambda_0$ is non-invertible in $\mathbb{H}$. Since $\mathbb{H}$ is a division algebra, $q_0-\lambda_0$ is non-invertible exactly when $q_0=\lambda_0$. As $\lambda_0$ is real, this requires $q_0$ to be the real scalar $\lambda_0$. If $q_0$ is not scalar the condition never holds, so the spectrum is empty. If $q_0=a1$, then for $\lambda_0=a$ every $\lambda_1\in\mathbb{R}$ gives $q-\lambda=\varepsilon(q_1-\lambda_1)$, which has zero primary part and is non-invertible; hence the whole line.

**Corollary.** The spectral radius, defined as the supremum of $|\lambda_0|$ over the spectrum, is $|a|$ when $q_0=a1$ and $0$ when the spectrum is empty (with the convention that the spectral radius of an element with empty real spectrum is $0$).

## The Complex Eigenvalues of the Primary Part

**Definition.** The **complex eigenvalues** of $q$ are the eigenvalues of the primary quaternion $q_0$ in its complex representation: the roots of
$$
\lambda^2-2a\lambda+|q_0|^2=0,\qquad q_0=a+v,\ a\in\mathbb{R},\ v\in\mathbb{R}^3,
$$
namely
$$
\lambda_{\pm}=a\pm i|v|.
$$

**Proposition.** When $v\neq0$ the eigenvalues $a\pm i|v|$ are non-real complex numbers; they are not elements of the real dual-number spectrum, which is empty in this case. When $v=0$ the two eigenvalues coincide at $a$, the dual-number spectrum is the line through $a$, and the secondary (dual) part $q_1$ does not enter the spectrum.

*Proof.* The characteristic polynomial of left multiplication by $q_0$ on $\mathbb{C}\otimes\mathbb{H}$ is $(\lambda-a)^2+|v|^2$, with roots $a\pm i|v|$; the comparison with the dual-number spectrum is the theorem above.

## Summary

The dual-number spectrum of $q=q_0+\varepsilon q_1$ is empty unless the primary part is a real scalar $a$, in which case it is the line $a+\varepsilon\mathbb{R}$. The complex eigenvalues of the primary quaternion are $a\pm i|v|$ for $q_0=a+v$; they are not in the real dual-number spectrum. The dual part $q_1$ does not affect the spectrum.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\sigma(q)$ | Dual-number spectrum |
| $\lambda=\lambda_0+\varepsilon\lambda_1$, $\lambda_0,\lambda_1\in\mathbb{R}$ | Dual scalar |
| $q_0=a+v$ | Primary scalar and vector parts |
| $a\pm i|v|$ | Complex eigenvalues of $q_0$ |

## Further Reading

- John Conway and Derek Smith, *On Quaternions and Octonions* (A K Peters, 2003), for the quaternion spectrum.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
