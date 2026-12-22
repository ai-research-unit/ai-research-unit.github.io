# __The Spectrum and the Symmetric Functions on the Two Sectors__

## Introduction

For a degree-two element $x$ the spectrum is the root set of the reduced polynomial $p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$, and its two symmetric functions are the sum $\tau(x)$ and the product $\nu(x)$. This article compares the polynomial and its roots on the two sectors, proves that in the real standing setting the linear coefficient vanishes on the material sector while it can be non-zero on the informational sector, explains why the parity of a coefficient is a property of a complexified centre rather than a general consequence, and records the real/imaginary dichotomy of the biquaternion instance. The general reduced polynomial and its coefficients are [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html); the discriminant is [The Discriminant on the Two Sectors](the-discriminant-on-the-two-sectors.html); the biquaternion instance is [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. For a degree-two element $x$ the reduced polynomial is $p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$ with coefficients in the centre $Z(A)$, so $x^{2}=\tau(x)x-\nu(x)1$. The discriminant is $\Delta(x)=\tau(x)^{2}-4\nu(x)$; the roots are $\eta_\pm=\tfrac12(\tau(x)\pm\sqrt{\Delta(x)})$.

## The Reduced Polynomial on a Sector

**Proposition (the roots and the symmetric functions).** For a degree-two element $x$, the roots of $p_x$ satisfy
$$
\eta_++\eta_-=\tau(x),\qquad \eta_+\eta_-=\nu(x),\qquad (\eta_+-\eta_-)^{2}=\Delta(x).
$$
The root set is the spectrum of $x$; the two elementary symmetric functions of the spectrum are $\tau(x)$ and $\nu(x)$.

*Proof.* Vieta's formulas for a monic quadratic with coefficients $-\tau$ and $\nu$; the discriminant formula is the square of the root difference. $\square$

**Proposition (the real standing setting: the trace coefficient on the material sector).** Suppose the reduced coefficients $\tau(x)$ and $\nu(x)$ are central and fixed by $\sigma$; this holds in particular when they are real scalars. If $x\in A^{-}$ is degree-two, then
$$
\tau(x)=0,\qquad p_x(\eta)=\eta^{2}+\nu(x),\qquad \Delta(x)=-4\nu(x).
$$
On $A^{+}$ no such vanishing is forced: $\tau(x)$ can be any central scalar.

*Proof.* Apply $\sigma$ to $x^{2}-\tau(x)x+\nu(x)=0$. Since $\sigma(x^{2})=(\sigma x)^{2}=x^{2}$, $\sigma(\tau(x))=\tau(x)$, $\sigma(x)=-x$ and $\sigma(\nu(x))=\nu(x)$,
$$
x^{2}+\tau(x)x+\nu(x)=0.
$$
Subtracting the two relations gives $2\tau(x)x=0$. If $x\ne0$ then $\tau(x)=0$; if $x=0$ then $\tau(x)=0$ because $\tau$ is linear. The remaining statements follow by substituting $\tau(x)=0$ in $p_x$ and $\Delta$. On $A^{+}$ the two relations coincide and no constraint on $\tau(x)$ follows. $\square$

The proposition is the general reason why the material sector of a real quadratic algebra is traceless: for the quaternion algebra every vector part has trace zero, and in the split quaternion algebra every element of $\mathfrak{sl}_2(\mathbb R)$ has zero trace.

## Complexified Centre and Parity

**Proposition (the parity of the reduced trace).** Suppose the centre $Z(A)$ is stable under $\sigma$ and the reduced trace is equivariant:
$$
\tau(\sigma x)=\sigma\bigl(\tau(x)\bigr),\qquad x\in A.
$$
Then for $x\in A^{s}$ with $s=+1$ on $A^{+}$ and $s=-1$ on $A^{-}$,
$$
\sigma\bigl(\tau(x)\bigr)=s\,\tau(x).
$$
Thus an equivariant trace coefficient is fixed on $A^{+}$ and anti-fixed on $A^{-}$. If in addition $\sigma$ fixes the centre pointwise, $\sigma(\tau(x))=\tau(x)$ and the conclusion on $A^{-}$ is $\tau(x)=0$, which is the real proposition above.

*Proof.* For $x\in A^{s}$ we have $\sigma x=sx$, so $\sigma(\tau(x))=\tau(\sigma x)=\tau(sx)=s\tau(x)$. If $\sigma$ fixes the centre, then $s\tau(x)=\tau(x)$ gives $\tau(x)=0$ on $A^{-}$. $\square$

The parity statement is therefore meaningful only when the coefficients lie in a central subalgebra on which $\sigma$ acts nontrivially. In the real standing setting the centre is fixed and there is no sign parity: the coefficient on $A^{-}$ simply vanishes. In a complexified centre such as $\mathbb C$ with conjugation acting by $\bar{\phantom{z}}$, an equivariant coefficient can be fixed (real) on $A^{+}$ and anti-fixed (purely imaginary) on $A^{-}$, and the two kinds of roots interchange.

**The biquaternion instance.** In $\mathbb B$ the centre is $\mathbb C$ and $\sigma={}^{*}$ acts on it by conjugation; the reduced trace $\tau(\tilde Q)=2\,\mathrm{Sc}(\tilde Q)$ is equivariant. Hence $\tau$ is fixed on $\mathbb B_\Psi$ and anti-fixed on $\mathbb B_\Phi$: for $\tilde Q=q_te_t+i\vec q'\in\mathbb B_\Psi$ with $q_t\in\mathbb R$, $\tau(\tilde Q)=2q_t\in\mathbb R$; for $\tilde Q=iq'_te_t+\vec q\in\mathbb B_\Phi$ with $q'_t\in\mathbb R$, $\tau(\tilde Q)=2iq'_t\in i\mathbb R$. The reduced norm is the quaternionic norm $N(\tilde Q)=Q_t^{2}+B^{2}$; it is real on each sector, $q_t^{2}-|\vec q'|^{2}$ on $\mathbb B_\Psi$ and $-q'_t{}^{2}+|\vec q|^{2}$ on $\mathbb B_\Phi$. On $\mathbb B_\Psi$ the roots are $q_t\mp|\vec q'|$ (real); on $\mathbb B_\Phi$ they are $i(q'_t\pm|\vec q|)$ (purely imaginary). This is the sign parity of the biquaternion instance; it is a property of its complexified centre and not a general theorem about sectors.

## The Discriminant and the Type of the Roots

**Proposition (type of roots).** For a degree-two element with real coefficients:
- $\Delta(x)>0$: two distinct real roots;
- $\Delta(x)<0$: a pair of complex conjugate non-real roots;
- $\Delta(x)=0$: a double real root.
For a degree-two element with complex coefficients no such trichotomy into real and imaginary types holds without further information on the arguments of the coefficients; the biquaternion case has the dichotomy *real* on $\mathbb B_\Psi$ and *purely imaginary* on $\mathbb B_\Phi$ because the coefficient $\tau$ is real there and purely imaginary here.

*Proof.* The sign of the discriminant of a monic quadratic with real coefficients determines the type; for complex coefficients the roots are $\tfrac12(\tau\pm\sqrt{\Delta})$ and the type depends on the complex values of $\tau$ and $\Delta$. $\square$

The discriminant itself is compared across the sectors in [The Discriminant on the Two Sectors](the-discriminant-on-the-two-sectors.html); the exchange acts by $\Delta(Jx)=-\Delta(x)$ for a central exchange, so it interchanges the signs of the discriminant and, in the real case, the real and non-real types. In the biquaternion instance the exchange maps the real-root spectrum of $\mathbb B_\Psi$ to the purely imaginary-root spectrum of $\mathbb B_\Phi$, in agreement with the dictionary $(q'_t,\vec q)\leftrightarrow(q_t,\vec q')$.

## Additivity and Multiplicativity

When the reduced trace is additive as a function of the element, $\tau(x+y)=\tau(x)+\tau(y)$; when the reduced norm is multiplicative, $\nu(xy)=\nu(x)\nu(y)$ and $N(xy)=N(x)N(y)$ in the quadratic instances where $\nu=N$. These are properties of the particular algebra, not of the general sector hypotheses; the general theory uses only that $\tau(x)$ and $\nu(x)$ are the two symmetric functions of the reduced polynomial. For a sector element $x$, the spectrum of $x$ is obtained from that of $-x$ by negation ($\tau(-x)=-\tau(x)$, $\nu(-x)=\nu(x)$), and an exchange sends the spectrum of $x\in A^{+}$ to the spectrum of $Jx\in A^{-}$ with the linear coefficient multiplied by $j$ and the constant coefficient negated.

## Summary

For a degree-two element the reduced polynomial is $\eta^{2}-\tau(x)\eta+\nu(x)$ with roots summing to $\tau(x)$ and multiplying to $\nu(x)$; the discriminant is the squared root difference. In the real standing setting the coefficients are fixed by $\sigma$, and on the material sector this forces $\tau(x)=0$ and $\Delta=-4\nu$; no such vanishing is forced on $A^{+}$. When the centre is complexified and $\sigma$ acts on it nontrivially, an equivariant reduced trace is fixed on $A^{+}$ and anti-fixed on $A^{-}$; in the biquaternion instance the spectrum is real on $\mathbb B_\Psi$ and purely imaginary on $\mathbb B_\Phi$. The parity statement is a property of a complexified centre, not a consequence of the sector decomposition.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$ | reduced polynomial of a degree-two element |
| $\eta_\pm$ | the two roots |
| $\Delta(x)=\tau(x)^{2}-4\nu(x)$ | discriminant |
| $\tau(x)$ | linear coefficient (reduced trace) |
| $\nu(x)$ | constant coefficient (reduced norm) |

## Further Reading

- [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html). The reduced polynomial and the discriminant in the general theory.
- [Regularity and Radiality: The Two Quadratic Conditions](regularity-and-radiality-the-two-quadratic-conditions.html). The two conditions and the strata.
- [The Discriminant on the Two Sectors](the-discriminant-on-the-two-sectors.html). The discriminant and the non-radial sets.
- [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html). The biquaternion instance.
- [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html). The scaling of the coefficients by a central exchange.
- [The Biquaternion Sectors as an Instance of the Synthesis](the-biquaternion-sectors-as-an-instance-of-the-synthesis.html). The instance summary.
