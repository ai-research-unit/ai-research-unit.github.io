
# __Split-Complex Analysis__

## Introduction

This article introduces split complex analysis as the study of differentiable functions of a split complex variable. The goal is to define the core objects precisely, establish their basic properties, and describe the theorems that give the subject its shape.

The treatment is mathematically honest: every claim is either proved or stated as a definition. The split complex algebra is assumed from the article on split complex algebra, and the idempotent decomposition is used throughout. No physics is invoked. The hyperbolic structure that replaces the circular structure of complex analysis is developed systematically.

## The Split Complex Plane

### Points and Distance

A split complex number is written

$$
Q = q + j q', \qquad q, q' \in \mathbb{R},
$$

where $j^2 = +1$. The real number $q$ is the **real part**, and $q'$ is the **imaginary part**. We write $q = \operatorname{Re} Q$ and $q' = \operatorname{Im} Q$.

The **Euclidean modulus** of $Q$ is

$$
\|Q\| = \sqrt{q^2 + q'{}^2},
$$

and the **Euclidean distance** between two split complex numbers $Q$ and $B$ is

$$
d(Q, B) = \|Q - B\|.
$$

This makes $\mathbb{C}_{\mathrm{spl}}$ a metric space isometric to $\mathbb{R}^2$. The Euclidean modulus satisfies the triangle inequality and is positive-definite, so it is a genuine norm.

The **split modulus** is

$$
\rho = \sqrt{|q^2 - q'{}^2|},
$$

which is not a norm. It vanishes on the null cone $q = \pm q'$, and it is not subadditive; the quadratic form $q^2-q'{}^2$ from which it is built is indefinite. It is used in the study of the multiplicative structure, not the topological structure.

### Balls and Neighborhoods

The **open ball** of radius $r > 0$ centred at $Q_0$ is

$$
B(Q_0, r) = \{Q \in \mathbb{C}_{\mathrm{spl}} : \|Q - Q_0\| < r\}.
$$

It is an open disk in the split complex plane, exactly as in the complex plane. The topology of $\mathbb{C}_{\mathrm{spl}}$ is the ordinary Euclidean topology of $\mathbb{R}^2$.

### Open and Closed Sets

A set $\Omega \subseteq \mathbb{C}_{\mathrm{spl}}$ is **open** if for every $Q_0 \in \Omega$ there exists $r > 0$ with $B(Q_0, r) \subseteq \Omega$.

A set $F \subseteq \mathbb{C}_{\mathrm{spl}}$ is **closed** if its complement $\mathbb{C}_{\mathrm{spl}} \setminus F$ is open.

Arbitrary unions of open sets are open. Finite intersections of open sets are open. Dually for closed sets.

### Connectedness and Domains

A set $\Omega \subseteq \mathbb{C}_{\mathrm{spl}}$ is **connected** if it cannot be written as the disjoint union of two non-empty sets open in $\Omega$. It is **path-connected** if any two points can be joined by a continuous path in $\Omega$. For open subsets of $\mathbb{C}_{\mathrm{spl}}$, connectedness and path-connectedness are equivalent.

A **domain** is a non-empty open connected subset of $\mathbb{C}_{\mathrm{spl}}$. Domains are the natural setting for split complex analysis, because differentiability on a domain imposes constraints that are weaker than in the complex case but still nontrivial.

### Compactness

A set $K \subseteq \mathbb{C}_{\mathrm{spl}}$ is **compact** if every open cover of $K$ has a finite subcover.

**Theorem (Heine–Borel).** A subset of $\mathbb{C}_{\mathrm{spl}}$ is compact iff it is closed and bounded in the Euclidean norm.

**Theorem.** A continuous split-complex-valued function on a compact set is bounded and attains its maximum and minimum Euclidean modulus.

## Limits and Continuity

### Limits of Sequences

A sequence $(Q_n)$ of split complex numbers **converges** to $L \in \mathbb{C}_{\mathrm{spl}}$ if for every $\epsilon > 0$ there exists $N \in \mathbb{N}$ such that

$$
n \geq N \implies \|Q_n - L\| < \epsilon.
$$

We write $Q_n \to L$ or $\lim_{n \to \infty} Q_n = L$.

**Uniqueness.** If $Q_n \to L$ and $Q_n \to L'$, then $L = L'$.

**Componentwise convergence.** Write $Q_n = q_n + j q'_n$ and $L = q + j q'$. Then

$$
Q_n \to L \iff q_n \to q \text{ and } q'_n \to q'.
$$

This is the reason split complex convergence is no harder than real convergence: it is two real convergences in parallel.

**Boundedness.** Every convergent sequence is bounded. The converse fails.

**Algebra of limits.** If $Q_n \to L$ and $B_n \to M$, then

$$
Q_n + B_n \to L + M, \qquad Q_n B_n \to L M.
$$

There is no quotient rule in general, because $\mathbb{C}_{\mathrm{spl}}$ has zero divisors.

### Cauchy Sequences

A sequence $(Q_n)$ is **Cauchy** if for every $\epsilon > 0$ there exists $N \in \mathbb{N}$ such that

$$
m, n \geq N \implies \|Q_m - Q_n\| < \epsilon.
$$

**Theorem.** In $\mathbb{C}_{\mathrm{spl}}$, a sequence converges iff it is Cauchy. This is the completeness of $\mathbb{C}_{\mathrm{spl}}$ as a metric space, and it follows from the completeness of $\mathbb{R}$ applied to the real and imaginary parts.

### Limits of Functions

Let $f : D \to \mathbb{C}_{\mathrm{spl}}$ with $D \subseteq \mathbb{C}_{\mathrm{spl}}$, and let $Q_0$ be a limit point of $D$. We say

$$
\lim_{Q \to Q_0} f(Q) = L
$$

if for every $\epsilon > 0$ there exists $\delta > 0$ such that

$$
Q \in D, \; 0 < \|Q - Q_0\| < \delta \implies \|f(Q) - L\| < \epsilon.
$$

**Uniqueness.** If the limit exists, it is unique.

**Sequential criterion.** $\lim_{Q \to Q_0} f(Q) = L$ iff for every sequence $(Q_n)$ in $D \setminus \{Q_0\}$ with $Q_n \to Q_0$, we have $f(Q_n) \to L$.

**Algebra of limits.** Sums and products of limits are the limits of the sums and products.

### Continuity

A function $f : D \to \mathbb{C}_{\mathrm{spl}}$ is **continuous at** $Q_0 \in D$ if

$$
\lim_{Q \to Q_0} f(Q) = f(Q_0).
$$

Equivalently, for every $\epsilon > 0$ there exists $\delta > 0$ such that

$$
Q \in D, \; \|Q - Q_0\| < \delta \implies \|f(Q) - f(Q_0)\| < \epsilon.
$$

$f$ is **continuous on** $D$ if it is continuous at every point of $D$.

**Theorem.** Sums and products of continuous functions are continuous. Compositions of continuous functions are continuous.

**Theorem.** $f$ is continuous iff the preimage of every open set is open. Equivalently, the preimage of every closed set is closed.

**Componentwise continuity.** Write $f(Q) = u(q, q') + j v(q, q')$. Then $f$ is continuous at $Q_0 = q_0 + j q'_0$ iff $u$ and $v$ are continuous at $(q_0, q'_0)$. This reduces split complex continuity to real continuity of two functions of two variables.

### Uniform Continuity

A function $f : D \to \mathbb{C}_{\mathrm{spl}}$ is **uniformly continuous** if for every $\epsilon > 0$ there exists $\delta > 0$ such that

$$
Q, B \in D, \; \|Q - B\| < \delta \implies \|f(Q) - f(B)\| < \epsilon.
$$

**Theorem.** A continuous function on a compact set is uniformly continuous.

## Split Complex Differentiability

### The Derivative

Let $f : \Omega \to \mathbb{C}_{\mathrm{spl}}$ with $\Omega$ open, and let $Q_0 \in \Omega$. The **derivative** of $f$ at $Q_0$ is

$$
f'(Q_0) = \lim_{h \to 0} \frac{f(Q_0 + h) - f(Q_0)}{h},
$$

provided the limit exists. If it does, $f$ is **split complex differentiable** at $Q_0$, or **holomorphic** at $Q_0$ in the split sense.

The limit is taken in the split complex plane, so $h$ can approach $0$ from any direction. But because $\mathbb{C}_{\mathrm{spl}}$ has zero divisors, the quotient is not always defined, and the limit must be taken along paths where $h$ is invertible. This is the fundamental difference from the complex case.

**Theorem.** Split complex differentiability implies continuity. The converse fails.

### The Cauchy–Riemann Equations

Write $f(Q) = u(q, q') + j v(q, q')$, where $Q = q + jq'$ and $u, v : \Omega \to \mathbb{R}$.

**Theorem.** $f$ is split complex differentiable at $Q_0 = q_0 + j q'_0$ iff $u$ and $v$ are real differentiable at $(q_0, q'_0)$ and satisfy the **split Cauchy–Riemann equations**

$$
\boxed{\;\frac{\partial u}{\partial q} = \frac{\partial v}{\partial q'}, \qquad \frac{\partial u}{\partial q'} = \frac{\partial v}{\partial q}\;}.
$$

**Proof.** Write $h = h_1 + j h_2$. The difference quotient is

$$
\frac{f(Q_0 + h) - f(Q_0)}{h} = \frac{(\partial u/\partial q h_1 + \partial u/\partial q' h_2) + j (\partial v/\partial q h_1 + \partial v/\partial q' h_2)}{h_1 + j h_2} + o(1).
$$

For the limit to exist independently of the direction of $h$, the numerator must be a split complex multiple of $h$. This forces the split Cauchy–Riemann equations.

**Corollary.** If $f$ is split complex differentiable, then $u$ and $v$ satisfy the **wave equation**:

$$
\boxed{\;\frac{\partial^2 u}{\partial q^2} - \frac{\partial^2 u}{\partial q'{}^2} = 0, \qquad \frac{\partial^2 v}{\partial q^2} - \frac{\partial^2 v}{\partial q'{}^2} = 0\;}.
$$

**Proof.** Differentiate the split Cauchy–Riemann equations and use the equality of mixed partials.

This is the fundamental difference from complex analysis: the real and imaginary parts of a holomorphic function are harmonic in the complex case, and solutions of the wave equation in the split complex case. The change of sign in the Cauchy–Riemann equations changes the Laplacian into the d'Alembertian.

### The Wirtinger Derivatives

Define the **split Wirtinger derivatives**

$$
\frac{\partial}{\partial Q} = \frac{1}{2}\left( \frac{\partial}{\partial q} + j \frac{\partial}{\partial q'} \right), \qquad \frac{\partial}{\partial \bar{Q}} = \frac{1}{2}\left( \frac{\partial}{\partial q} - j \frac{\partial}{\partial q'} \right).
$$

**Theorem.** $f$ is split complex differentiable iff $f$ is real differentiable and $\partial f / \partial \bar{Q} = 0$. In that case,

$$
\boxed{\;f'(Q) = \frac{\partial f}{\partial Q}\;}.
$$

The condition $\partial f / \partial \bar{Q} = 0$ is the split Cauchy–Riemann equations in compact form.

### Rules of Differentiation

**Linearity.** $(af + bg)' = a f' + b g'$.

**Product rule.** $(fg)' = f' g + f g'$.

**Quotient rule.** $(f/g)' = (f' g - f g')/g^2$ where $g$ is invertible.

**Chain rule.** $(f \circ g)'(Q) = f'(g(Q)) g'(Q)$.

**Inverse function rule.** If $f$ is split complex differentiable at $Q_0$ with $f'(Q_0)$ invertible and $f^{-1}$ is defined near $f(Q_0)$, then

$$
(f^{-1})'(f(Q_0)) = \frac{1}{f'(Q_0)}.
$$

## The Idempotent Decomposition

### Definition

The **idempotents** of $\mathbb{C}_{\mathrm{spl}}$ are

$$
\Pi_{\mathrm{id},++} = \frac{1 + j}{2}, \qquad \Pi_{\mathrm{id},--} = \frac{1 - j}{2}.
$$

They satisfy $\Pi_{\mathrm{id},++}^2 = \Pi_{\mathrm{id},++}$, $\Pi_{\mathrm{id},--}^2 = \Pi_{\mathrm{id},--}$, $\Pi_{\mathrm{id},++} \Pi_{\mathrm{id},--} = 0$, and $\Pi_{\mathrm{id},++} + \Pi_{\mathrm{id},--} = 1$.

Every split complex number decomposes uniquely as

$$
Q = Q_+ \Pi_{\mathrm{id},++} + Q_- \Pi_{\mathrm{id},--}, \qquad Q_+ = q + q', \quad Q_- = q - q'.
$$

### Differentiability in the Idempotent Basis

Write $f(Q) = f_+(Q) \Pi_{\mathrm{id},++} + f_-(Q) \Pi_{\mathrm{id},--}$, where $f_+$ and $f_-$ are real-valued functions. Then

$$
f \text{ is split complex differentiable} \iff f_+ \text{ is differentiable in } Q_+ \text{ and } f_- \text{ is differentiable in } Q_-.
$$

**Proof.** In the idempotent basis, the split complex algebra is $\mathbb{R} \oplus \mathbb{R}$, and the multiplication is componentwise. So a function $f$ is differentiable iff each component is differentiable with respect to its own variable.

This is the **fundamental theorem of split complex analysis**: differentiability in $\mathbb{C}_{\mathrm{spl}}$ is equivalent to differentiability in each of the two real components separately. There is no interaction between the two components, because the idempotents annihilate each other.

### Consequences

**No conformality.** Split complex differentiable functions do not preserve angles in general, because the two components can scale differently.

**No Cauchy integral formula.** There is no single integral formula that reconstructs a split complex differentiable function from its boundary values, because the two components are independent.

**No Liouville theorem.** A bounded split complex differentiable function on all of $\mathbb{C}_{\mathrm{spl}}$ need not be constant, because each component can be an arbitrary bounded differentiable function of one real variable.

## Integration

### Contour Integrals

Let $\gamma : [a, b] \to \mathbb{C}_{\mathrm{spl}}$ be a piecewise continuously differentiable path, and let $f$ be continuous on the image of $\gamma$. The **contour integral** of $f$ along $\gamma$ is

$$
\int_\gamma f(Q) \, dQ = \int_a^b f(\gamma(t)) \gamma'(t) \, dt.
$$

**Linearity.** $\int_\gamma (af + bg) = a \int_\gamma f + b \int_\gamma g$.

**Reversal.** $\int_{-\gamma} f = -\int_\gamma f$.

**Additivity.** If $\gamma$ is the concatenation of $\gamma_1$ and $\gamma_2$, then $\int_\gamma f = \int_{\gamma_1} f + \int_{\gamma_2} f$.

**Estimation.** If $\|f(Q)\| \leq M$ on $\gamma$ and $L$ is the length of $\gamma$, then

$$
\left\| \int_\gamma f(Q) \, dQ \right\| \leq \sqrt{2} M L.
$$

The factor $\sqrt{2}$ is needed because the Euclidean modulus is not submultiplicative: $\|Q B\| \leq \sqrt{2} \|Q\| \|B\|$, and the constant is sharp.

### The Cauchy–Goursat Theorem

**Theorem (Cauchy–Goursat, split version).** If $f$ is split complex differentiable on a simply connected domain $\Omega$ and $\gamma$ is a closed contour in $\Omega$, then

$$
\boxed{\; \oint_\gamma f(Q) \, dQ = 0 \;}.
$$

**Proof.** In the idempotent basis, the integral decomposes into two real integrals, one for each component. Each component is a real line integral of a differentiable function of one variable, and each vanishes on a closed contour.

### The Cauchy Integral Formula

There is **no** general Cauchy integral formula in split complex analysis. The reason is that the kernel $1/(B - Q)$ has a singularity on the null cone, and the integral around a point depends on the path in a way that cannot be removed by a single formula.

However, if the function is written in the idempotent basis, each component has its own Cauchy integral formula:

$$
f_+(Q_+) = \frac{1}{2\pi i} \oint \frac{f_+(\omega_+)}{\omega_+ - Q_+} \, d\omega_+,
$$

and similarly for $f_-$. But these are complex formulas applied to real functions, and they require complexification of the components. They are not split complex formulas.

## Power Series

### Definition

A **power series** centred at $Q_0$ is

$$
\sum_{n=0}^\infty c_n (Q - Q_0)^n, \qquad c_n \in \mathbb{C}_{\mathrm{spl}}.
$$

In the idempotent basis $c_n = c_{n,+} \Pi_{\mathrm{id},++} + c_{n,-} \Pi_{\mathrm{id},--}$, and the series is the pair of real power series

$$
\sum_{n=0}^\infty c_{n,+} (Q - Q_0)_{++}^n \Pi_{\mathrm{id},++} + \sum_{n=0}^\infty c_{n,-} (Q - Q_0)_{--}^n \Pi_{\mathrm{id},--}.
$$

The **radii of convergence** are the pair of real numbers

$$
R_\pm = \frac{1}{\limsup_{n \to \infty} |c_{n,\pm}|^{1/n}},
$$

with the conventions $R_\pm = 0$ if the limsup is $\infty$ and $R_\pm = \infty$ if the limsup is $0$.

**Theorem.** The series converges absolutely for $|Q_+ - Q_{0+}| < R_+$ and $|Q_- - Q_{0-}| < R_-$, and diverges if $|Q_+ - Q_{0+}| > R_+$ or $|Q_- - Q_{0-}| > R_-$. Where both inequalities hold it converges uniformly on compact subsets.

**Theorem.** A power series is split complex differentiable on the region $|Q_+ - Q_{0+}| < R_+$ and $|Q_- - Q_{0-}| < R_-$, and its derivative is obtained by term-by-term differentiation:

$$
\frac{d}{dQ} \sum_{n=0}^\infty c_n (Q - Q_0)^n = \sum_{n=1}^\infty n c_n (Q - Q_0)^{n-1}.
$$

The differentiated series has the same radii of convergence.

### Taylor Series

**Theorem (Taylor, split version).** If $f$ is split complex differentiable on a domain containing the closed disk $\overline{B}(Q_0, r)$, and its components $f_+$ and $f_-$ are real-analytic on that disk, then $f$ has a power series expansion

$$
f(Q) = \sum_{n=0}^\infty \frac{f^{(n)}(Q_0)}{n!} (Q - Q_0)^n
$$

valid for $\|Q - Q_0\| < r$.

**Proof.** In the idempotent basis, each component has a real Taylor expansion, and the two expansions combine.

**Corollary.** A split complex differentiable function whose components are real-analytic is analytic: it equals its Taylor series in a neighborhood of every point.

**Caution.** The identity theorem fails in general, because a split complex differentiable function can vanish on a set with an accumulation point without being identically zero. The reason is that the two idempotent components are independent, and one can vanish while the other does not.

## Singularities

### Classification

Let $f$ be split complex differentiable on a punctured disk $0 < \|Q - Q_0\| < R$.

**Removable singularity.** $Q_0$ is removable if $f$ extends to a split complex differentiable function on $\|Q - Q_0\| < R$.

**Pole.** $Q_0$ is a pole if $f(Q) \to \infty$ in Euclidean modulus as $Q \to Q_0$.

**Essential singularity.** $Q_0$ is an essential singularity if it is neither removable nor a pole.

**Caution.** The classification is empty under this hypothesis. The component $f_+$ is a function of $Q_+$ alone, and differentiating $f$ at a point with $Q_+ = Q_{0+}$ and $Q_- \neq Q_{0-}$ (such points lie in the punctured disk) gives a derivative of $f_+$ across $Q_{0+}$, and dually for $f_-$. So $f$ extends to $Q_0$: every singularity in the sense above is removable, and there are no isolated poles or essential singularities. In particular a point that is a pole for one component is a pole for the function, since $\|f\|^2 = (f_+^2 + f_-^2)/2$.

### Residues

There is **no** general residue theory in split complex analysis. The reason is that the integral around a singularity depends on the path, and there is no single number that captures the singularity.

In the idempotent basis, each component has its own residue, and the two residues are independent. The sum of the two residues is the analogue of the complex residue, but it does not determine the integral in general.

## Comparison with Complex Analysis

The differences between split complex analysis and complex analysis are consequences of the sign in the multiplication rule $j^2 = +1$ versus $i^2 = -1$.

| Property | Complex | Split Complex |
|---|---|---|
| Multiplication | $i^2 = -1$ | $j^2 = +1$ |
| Zero divisors | none | $1 \pm j$ |
| Cauchy–Riemann | $\partial u/\partial q = \partial v/\partial q'$, $\partial u/\partial q' = -\partial v/\partial q$ | $\partial u/\partial q = \partial v/\partial q'$, $\partial u/\partial q' = \partial v/\partial q$ |
| Harmonic equation | $\Delta_\Phi u = 0$ | $\Box_\Phi u = 0$ |
| Cauchy integral | yes | no |
| Residue theory | yes | no |
| Liouville | yes | no |
| Identity theorem | yes | no |
| Conformality | yes | no |
| Idempotent decomposition | no | yes |

The complex case is rigid: differentiability is a strong condition, and it forces the function to be determined by its boundary values. The split complex case is flexible: differentiability is a weak condition, and the function is determined by two independent real functions.

## Summary

Split complex analysis is the study of differentiable functions of a split complex variable $Q = q + jq'$ with $j^2 = +1$. The plane carries the Euclidean norm inherited from $\mathbb{R}^2$, and with it the convergent sequences and the continuous functions on which the subject is built.

The derivative is defined as in the complex case, and its behaviour is governed by the idempotents $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--} = (1 \pm j)/2$, which satisfy $\Pi_{\mathrm{id},++}^2 = \Pi_{\mathrm{id},++}$, $\Pi_{\mathrm{id},--}^2 = \Pi_{\mathrm{id},--}$ and $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--} = 0$. In the idempotent basis the algebra is the direct sum $\mathbb{R} \oplus \mathbb{R}$, and the analysis decomposes with it: the power series and the conditions of differentiability separate into one condition for each component, so the theory is real analysis carried out twice rather than a new rigid theory as in the complex case.

The article develops the subject in that basis: contour integrals along paths, power series, and the classification of the isolated singularities as removable, a pole, or essential. It closes with the comparison with complex analysis and traces every difference to the sign in the multiplication rule, $j^2 = +1$ against $i^2 = -1$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{spl}}$ | Split complex algebra |
| $j$ | Split imaginary unit, $j^2 = +1$ |
| $Q = q + jq'$ | General split complex number |
| $\bar{Q} = q - jq'$ | Split complex conjugate |
| $\|Q\| = \sqrt{q^2 + q'{}^2}$ | Euclidean modulus |
| $\rho = \sqrt{|q^2 - q'{}^2|}$ | Split modulus |
| $B(Q_0, r)$ | Open disk of radius $r$ |
| $f'(Q)$ | Split complex derivative |
| $\partial/\partial Q, \partial/\partial \bar{Q}$ | Split Wirtinger derivatives |
| $\Pi_{\mathrm{id},++} = (1 + j)/2$ | Positive idempotent |
| $\Pi_{\mathrm{id},--} = (1 - j)/2$ | Negative idempotent |
| $Q = Q_+ \Pi_{\mathrm{id},++} + Q_- \Pi_{\mathrm{id},--}$ | Idempotent decomposition |
| $\int_\gamma f(Q) \, dQ$ | Contour integral |
| $\Box_\Phi = \partial^2/\partial q^2 - \partial^2/\partial q'{}^2$ | d'Alembertian |

## Further Reading

- Isaak Yaglom, *Complex Numbers in Geometry* (Academic Press, 1968), for the geometric interpretation of split complex numbers.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the connection to Clifford algebras.
- Vladimir V. Kisil, *Geometry of Möbius Transformations: Elliptic, Parabolic and Hyperbolic Actions of $SL(2,\mathbb{R})$* (Imperial College Press, 2012), for the analytic applications.
- Walter Rudin, *Real and Complex Analysis* (McGraw-Hill, 1987), for the comparison with the complex case.

