# __The Regular Radial Stratum in the Material Sector__

## Introduction

The regular radial stratum is the open dense cell of the material slice on which the quaternionic norm does not vanish and the vector part does not vanish:
$$
\Sigma_{11}=\{\tilde Q=iq'_te_t+\vec q\in\mathbb{B}_\Phi:\ N(\tilde Q)\neq0,\ \vec q\neq0\}
=\{\tilde Q:\ q'_t{}^2\neq|\vec q|^2,\ \vec q\neq0\}.
$$
It has real dimension four and three connected components: the future timelike region $N<0$, $q'_t>0$; the past timelike region $N<0$, $q'_t<0$; and the spacelike region $N>0$.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the regular radial cell | [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the regular split of the material slice | [The Spin-One Anti-Hermitian Subspace and the Regular Split](the-spin-one-anti-hermitian-subspace-and-the-regular-split.html) |
| the regular and radial strata | [The Spin-One Anti-Hermitian Subspace and the Regular and Radial Strata](the-spin-one-anti-hermitian-subspace-and-the-regular-and-radial-strata.html) |
| the level sets of $N$ | [The Squaring Map and the Level Sets of $N$ in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html) |
| the congruence action | [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html) |

## Components and Level Sets

The equation $N(\tilde Q)=-q'_t{}^2+|\vec q|^2$ gives the three components.

- $N=-m^2<0$ with $q'_t>0$: the future sheet of the two-sheeted hyperboloid $q'_t=\sqrt{m^2+|\vec q|^2}$, $m>0$.
- $N=-m^2<0$ with $q'_t<0$: the past sheet $q'_t=-\sqrt{m^2+|\vec q|^2}$.
- $N=s^2>0$: the one-sheeted hyperboloid $|\vec q|=\sqrt{s^2+q'_t{}^2}$, $s>0$, connected across $q'_t=0$.

The level sets of $H=q'_t{}^2+|\vec q|^2$ are the three-spheres $H=r^2$. The map
$$
(q'_t,\vec q)\longmapsto \bigl(H,N,\vec n,\operatorname{sgn}q'_t\bigr),
\qquad \vec n=\vec q/|\vec q|\in S^2,
$$
is a diffeomorphism from the two timelike components and from each of the halves $q'_t>0$ and $q'_t<0$ of the spacelike component onto its image in $\{(H,N):H>|N|\}\times S^2\times\{\pm1\}$, with $H+N=2|\vec q|^2$ and $H-N=2q'_t{}^2$ when $H>|N|$; the locus $q'_t=0$ is the single two-sphere $H=N$ with $\vec n\in S^2$.

## Spectrum and Potency

For $\tilde Q=iq'_te_t+\vec q$ the characteristic polynomial has the roots
$$
\eta_\pm=i\bigl(q'_t\pm|\vec q|\bigr).
$$
On $\Sigma_{11}$ the two roots are distinct and non-zero: distinct because $|\vec q|\neq0$, non-zero because $N(\tilde Q)\neq0$. The element is apotent: no non-zero complex multiple is idempotent, unipotent or nilpotent.

The inverse is
$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N(\tilde Q)}
=\frac{iq'_te_t-\vec q}{-q'_t{}^2+|\vec q|^2},
$$
with $N(\tilde Q)\neq0$ on the stratum.

## Orbits and Boundaries

The congruence group $\mathrm{Sd}_{\tilde Q}(\tilde Q_1)=\tilde Q\tilde Q_1\tilde Q^*$ with $|N(\tilde Q)|=1$ preserves $N$, hence the three components and each level set of $N$; the unitary subgroup preserves $H$. The boundary of $\Sigma_{11}$ in $\mathbb{B}_\Phi$ is the union of the null cone $\mathcal{N}_\Phi$ and the imaginary scalar line:
$$
\partial\Sigma_{11}=(\mathcal{N}_\Phi\cup\{0\})\cup i\mathbb{R}e_t,
\qquad
\overline{\Sigma_{11}}=\mathbb{B}_\Phi.
$$

## Limits

The article treats the cell as a semialgebraic subset of the real slice. It does not use a mass shell, a four-momentum, a time orientation or a metric interpretation of the components; the words future, past and spacelike name the signs of $N$ and $q'_t$ only.

## Summary

$\Sigma_{11}$ is the open dense complement of the null cone and the scalar line in $\mathbb{B}_\Phi$. It has dimension four and three components: the two sheets of $N=-m^2<0$ and the one-sheeted hyperboloid $N=s^2>0$, with the chart $(H,N,\vec n,\operatorname{sgn}q'_t)$ on each half $q'_t>0$ and $q'_t<0$. Its elements are invertible and apotent, with distinct non-zero eigenvalues $\eta_\pm=i(q'_t\pm|\vec q|)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{11}$ | the regular radial stratum |
| $H,N$ | $q'_t{}^2+\lvert\vec q\rvert^2$ and $-q'_t{}^2+\lvert\vec q\rvert^2$ |
| $\eta_\pm$ | the roots $i(q'_t\pm\lvert\vec q\rvert)$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html). The partition and the other three cells.
- [The Regular Non-Radial Stratum in the Material Sector](material-theory-regular-non-radial-stratum.html). The scalar line.
- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html). The group action on the components.
