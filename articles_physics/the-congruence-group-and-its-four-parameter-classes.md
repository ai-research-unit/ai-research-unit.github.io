# __The Congruence Group and Its Four Parameter Classes__

----> <a href="../articles_physics_simplified/the-congruence-group-and-its-four-parameter-classes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

The congruence
$$
C_g(x)=gx\sigma(g)
$$
is the two-sided action of the ambient algebra on its sectors. For every $g\in A$ and $x\in A^{\pm}$, $C_g(x)\in A^{\pm}$; the map is linear, $C_{g_1g_2}=C_{g_1}\circ C_{g_2}$, and $C_g$ is invertible exactly when $g$ is invertible. When $N$ is multiplicative and $\sigma$-invariant, $N(C_g x)=N(g)N(x)N(\sigma(g))$, so the unit-norm subgroup preserves $N$.

This article states the Lie algebra of the congruence group and the four classes of its one-parameter subgroups. It is a statement about a group acting on both sectors; no state, positive cone, Gibbs state or entropy is assumed.

## The Lie Algebra of the Congruence Group

Differentiate along $g=e^{tZ}$:
$$
\left.\frac{d}{dt}\right|_{t=0}C_{e^{tZ}}(x)=Zx+x\sigma(Z).
$$
For $Z\in A^{-}$ this is the adjoint action $[Z,x]$, the compact material action. For $Z\in A^{+}$ it is the Jordan action $Zx+xZ$, the boost direction. In the biquaternion instance, subtracting the trace,
$$
\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=A^{-}_{\mathrm{tr}}\oplus A^{+}_{\mathrm{tr}},
\qquad
A^{-}_{\mathrm{tr}}=\operatorname{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\},\quad
A^{+}_{\mathrm{tr}}=\operatorname{span}_{\mathbb R}\{i\vec e_x,i\vec e_y,i\vec e_z\}.
$$
The first summand is compact rotation, the second hyperbolic boost. The central line $i\mathbb R e_t$ acts trivially, so the effective algebra is the displayed traceless part.

## The Four Classes of One-Parameter Subgroups

For a traceless generator $X$ put
$$
\Delta=-\det X=\lambda^{2},
$$
where $\lambda$ is either eigenvalue of $X$. Then $X^{2}=\Delta I$, and the four classes are:

1. **elliptic**: $\Delta\in\mathbb R$, $\Delta<0$; eigenvalues $\pm i\lambda$; the flow is periodic;
2. **hyperbolic**: $\Delta\in\mathbb R$, $\Delta>0$; eigenvalues $\pm\lambda$; the flow is non-periodic and unbounded;
3. **parabolic**: $\Delta=0$, $X\neq0$; $X$ is nilpotent; $e^{tX}=I+tX$ grows polynomially;
4. **loxodromic**: $\Delta\in\mathbb C\setminus\mathbb R$; the eigenvalues have both real and imaginary parts; the flow spirals.

Every non-zero traceless generator belongs to exactly one class, and the class is invariant under conjugation by the unit-norm congruence group and under positive rescaling.

In the biquaternion algebra a rotation and a boost rotor are
$$
g^{\mathrm{rot}}_\theta=\cos(\theta/2)e_t+\sin(\theta/2)\vec u,
\qquad
g^{\mathrm{bst}}_\theta=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u,
$$
both of norm one. The rotation has trace $2\cos(\theta/2)\in[-2,2]$ and is elliptic; the boost has trace $2\cosh(\theta/2)>2$ and is hyperbolic. Their generators are
$$
X^{\mathrm{rot}}=\vec u\in A^{-}_{\mathrm{tr}},\qquad
X^{\mathrm{bst}}=i\vec u\in A^{+}_{\mathrm{tr}},
$$
with $\Delta(\vec u)=-1$ and $\Delta(i\vec u)=+1$. For a general traceless generator $X=\alpha\vec u+i\beta\vec v$ with $c=\vec u\cdot\vec v$,
$$
\Delta=\beta^{2}-\alpha^{2}-2i\alpha\beta c.
$$
Thus the pure hyperbolic class is exactly $A^{+}_{\mathrm{tr}}$, the pure elliptic class is $A^{-}_{\mathrm{tr}}$, and the internal material Lie algebra contains no hyperbolic one-parameter subgroup.

## Boundary

The four-class classification is a group-theoretic statement on the congruence group, not a thermal classification. No class is identified with a temperature, a Gibbs weight or an entropy. The hyperbolic class is the class of boosts; the elliptic class is the class of rotations.

## Further Reading

- Mathematics source: [The Congruence Group and Its Four Parameter Classes](../articles_maths/the-congruence-group-and-its-four-parameter-classes.html).
- [The Internal Lie Algebra of the Material Sector Is Compact](the-internal-lie-algebra-of-the-material-sector-is-compact.html).
- [The Hyperbolic Congruence Orbit on the Material Sector](the-hyperbolic-congruence-orbit-on-the-material-sector.html).
