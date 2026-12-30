# __Quaternion and Reduced-Biquaternion Cryptography (simplified)__

----> <a href="../articles_physics/quaternion-and-reduced-biquaternion-cryptography.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Over a finite field the quaternion algebra is split, $\mathbb{H}_q\cong M_2(\mathbb{F}_q)$ for odd $q$, with unit group $GL_2(\mathbb{F}_q)$, norm test $N(x)\neq0$ for invertibility and the isotropic cone as zero divisors; the reduced biquaternion algebra is commutative and semisimple, $\mathbb{F}_q^4$ for $q\equiv1\pmod4$ and $\mathbb{F}_{q^2}\times\mathbb{F}_{q^2}$ for $q\equiv3\pmod4$, with an abelian unit group. Key exchange in the quaternion algebra therefore takes place in $GL_2(\mathbb{F}_q)$, where the conjugacy search is a linear system, and key exchange in the reduced biquaternion algebra is the discrete logarithm in $\mathbb{F}_q$ or $\mathbb{F}_{q^2}$; neither algebra supplies a new hard problem.

**Symbols:** $\mathbb{H}_q$ the quaternion algebra over $\mathbb{F}_q$, basis $1,i,j,k$; $N(x)=x_0^2+x_1^2+x_2^2+x_3^2$ the norm; $x^*=x_0-x_1i-x_2j-x_3k$ the conjugate; $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$ the reduced biquaternion algebra with basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$; $Q_\pm=Q_t\mp iQ_r$ the idempotent coordinates; $GL_2(\mathbb{F}_q)$ the unit group of $\mathbb{H}_q$; $\mathbb{F}_{q^2}$ the quadratic field of $t^2+1$ when it is irreducible.

## The Load-Bearing Ideas

### 1. The finite-field quaternion is a matrix algebra

$\mathbb{H}_q$ is central simple of dimension four; by Wedderburn–Artin and Wedderburn's little theorem it is $M_2(\mathbb{F}_q)$: if $q\equiv1\pmod4$ then $t^2=-1$ has a root $r$ and $(i-r)(i+r)=0$; if $q\equiv3\pmod4$ the norm form is isotropic. The unit group is $GL_2(\mathbb{F}_q)$ of order $(q^2-1)(q^2-q)=q(q-1)^2(q+1)$, the invertibility test is $N(x)\neq0$ with $x^{-1}=x^*/N(x)$, and the nonzero zero divisors are the cone $N(x)=0$ of $(q+1)(q^2-1)$ elements.

### 2. The finite-field reduced biquaternion is a product of fields

$\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)=\mathbb{F}_q[t]/(t^2+1)\otimes\mathbb{F}_q[s]/(s^2+1)$ is $\mathbb{F}_q^4$ when $q\equiv1\pmod4$ and $\mathbb{F}_{q^2}\times\mathbb{F}_{q^2}$ when $q\equiv3\pmod4$; the unit group is $(\mathbb{F}_q^{\ast})^4$ of order $(q-1)^4$ or $(\mathbb{F}_{q^2}^{\ast})^2$ of order $(q^2-1)^2$, abelian in both cases. The four (or two) idempotent coordinates are the invertibility test; the zero divisors are the elements with a zero coordinate.

### 3. The protocols and their collapse

Key exchange in $\mathbb{H}_q$ is key exchange in $GL_2(\mathbb{F}_q)$: the conjugacy search reduces to the linear system $Xa=a'X$, the conjugacy class of a nonscalar $2\times2$ matrix is fixed by its trace and determinant, and the abelian discrete logarithm is broken by Shor. Key exchange in $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$ runs in an abelian group and reduces to the discrete logarithm in the cyclic factors. No hardness proof is carried by either algebra.

### 4. The arithmetic ledger

| algebra | representation | product | inverse |
| --- | --- | --- | --- |
| $\mathbb{H}_q$ | four coordinates, naive | $16$ mults, $12$ adds | norm $4$ mults, $3$ adds; one division |
| $\mathbb{H}_q$ | $M_2(\mathbb{F}_q)$ | $8$ mults, $4$ adds | determinant $2$ mults; one division |
| $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$, $q\equiv1\pmod4$ | $\mathbb{F}_q^4$ | $4$ mults | $4$ inversions |
| $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$, $q\equiv3\pmod4$ | $\mathbb{F}_{q^2}^2$ | $6$ mults with Gauss's rule ($8$ naive) | $2$ inversions |

The finite-field quaternion is not cheaper than a $2\times2$ matrix, because it is one; the reduced biquaternion product is the cheapest.

### 5. The worked toy example over $\mathbb{F}_5$

In $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_5)\cong\mathbb{F}_5^4$ the roots of $t^2=-1$ are $2$ and $3$; $\breve Q=1+2i+3\vec u_{\mathrm r}+4i\vec u_{\mathrm r}$ has the idempotent coordinates $(3,2)$ at $i=2$ and $(2,2)$ at $i=3$, all nonzero, and the inverse $\breve Q^{-1}=4+3i+2\vec u_{\mathrm r}+i\vec u_{\mathrm r}$ with $\breve Q\breve Q^{-1}=1$; $\breve Z=1+2i$ has the coordinates $(0,0)$ at $i=2$ and is a zero divisor. In $\mathbb{H}_5$ the element $Q=1+2i+3j+4k$ has norm $30\equiv0$ and the $24$ nonzero $X$ with $QX=0$ include $X=j+3k$; the isotropic vectors including the zero number $145=q^3+q^2-q=125+25-5$, the units $480=(5^2-1)(5^2-5)=\lvert GL_2(\mathbb{F}_5)\rvert$; under $i\mapsto\mathrm{diag}(2,3)$, $j\mapsto\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, $k\mapsto\begin{pmatrix}0&2\\2&0\end{pmatrix}$, $Q$ is $\begin{pmatrix}0&1\\0&2\end{pmatrix}$ of determinant zero and $1+i$ is $\begin{pmatrix}3&0\\0&4\end{pmatrix}$ of determinant $2$. For $q=7$: $q\equiv3\pmod4$ and $\lvert\mathbb{B}_{\mathrm{red}}(\mathbb{F}_7)^{\ast}\rvert=48^2=2304$.

## What the Article Does Not Claim

It does not claim a hardness result: none is proved; the conjugacy search in $GL_2(\mathbb{F}_q)$ is linear algebra and the abelian discrete logarithm is quantum-broken. It does not claim the finite-field quaternion is a division algebra: it is $M_2(\mathbb{F}_q)$ with an isotropic cone of zero divisors. It does not claim the reduced biquaternion algebra can carry a non-commutative scheme: its unit group is abelian. It does not claim the classical real quaternion cryptography is the same case: over $\mathbb{R}$ the quaternion algebra is a division algebra. It does not claim either algebra is the biquaternion or the dual quaternion algebra.

## Five-Sentence Summary

1. Over a finite field $\mathbb{H}_q\cong M_2(\mathbb{F}_q)$: the norm $N(x)=\sum_ix_i^2$ decides invertibility, $x^{-1}=x^*/N(x)$, the unit group is $GL_2(\mathbb{F}_q)$ of order $(q^2-1)(q^2-q)$, and the zero divisors are the cone $N(x)=0$ of $(q+1)(q^2-1)$ elements.
2. The reduced biquaternion algebra is $\mathbb{F}_q^4$ for $q\equiv1\pmod4$ and $\mathbb{F}_{q^2}\times\mathbb{F}_{q^2}$ for $q\equiv3\pmod4$, with an abelian unit group of order $(q-1)^4$ or $(q^2-1)^2$ and the zero divisors on the vanishing idempotent coordinates.
3. Key exchange in $\mathbb{H}_q$ is key exchange in $GL_2(\mathbb{F}_q)$: the conjugacy search is the linear system $Xa=a'X$ and the conjugacy class is fixed by trace and determinant.
4. Key exchange in $\mathbb{B}_{\mathrm{red}}(\mathbb{F}_q)$ is an abelian discrete logarithm in $\mathbb{F}_q$ or $\mathbb{F}_{q^2}$, and no hardness is proved for either algebra.
5. Over $\mathbb{F}_5$: $\lvert\mathbb{H}_5^{\ast}\rvert=480$, the isotropic count is $145$, $\breve Q=1+2i+3\vec u_{\mathrm r}+4i\vec u_{\mathrm r}$ has coordinates $(3,2,2,2)$ and inverse $4+3i+2\vec u_{\mathrm r}+i\vec u_{\mathrm r}$, the unit group of the reduced algebra has order $256$, and over $\mathbb{F}_7$ its unit group has order $2304$.

## One-Sentence Version

Over a finite field the quaternion algebra is $M_2(\mathbb{F}_q)$ and the reduced biquaternion algebra is a product of fields, so the first offers only the matrix-group conjugacy search and the second only an abelian discrete logarithm: no new hard problem and an explicit invertibility test in both.

## What This Simplification Omits

- The proofs of the split theorem, the unit-group counts, the two-case structure theorem, the collapse, the conjugacy statement and the linear-system statement; the notation table and the further reading; the discussion of the braid-group protocol and the classical real quaternion case.

Kept: the claim; the symbol list; the two structure theorems and counts; the invertibility tests and the zero-divisor descriptions; the arithmetic ledger; every worked number: the roots $2,3$ mod $5$, the coordinates $(3,2)$ and $(2,2)$, the inverse $(4,3,2,1)$ coefficients, the zero divisor $1+2i$, the norm $30$, $24$ zero-divisor partners, $j+3k$, $145$, $480$, the matrices and their determinants $0$ and $2$, $256$, $2304$.
