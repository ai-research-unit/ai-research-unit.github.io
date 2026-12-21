# __The Isotropic Cone of the Bilinear Form on $\mathbb{C}^{3}$__

## Introduction

This article treats the quadratic form $B(Q)=\sum_{j=1}^{3}Q_{j}^{2}$ on $\mathbb{C}^{3}$, its isotropic cone $\mathcal C=\{Q:B(Q)=0\}$, the smooth conic in $\mathbb{CP}^{2}$ cut out by it — isomorphic to $\mathbb{CP}^{1}$ — the real picture, and the comparison with the null quadrics of the split-complex and split-quaternion algebras. The space is *The Complex Three-Dimensional Space*; the form is *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*; the projective space is *The Complex Projective Space $\mathbb{CP}^{2}$*. The general theory is *Quadrics* and *Isotropic Cones*.

**The isotropic cone in $\mathbb{C}^{3}$ is the union of the complex lines on which $B$ vanishes; it has complex dimension $2$ and an isolated singularity at the origin. Its projectivisation is a smooth conic in $\mathbb{CP}^{2}$, hence a copy of $\mathbb{CP}^{1}$.**

## The Cone and Its Projectivisation

**The cone is the affine quadric $Q_{1}^{2}+Q_{2}^{2}+Q_{3}^{2}=0$; its projectivisation is a smooth conic.**

**Definition.** The **isotropic cone** of $B$ is $\mathcal C=\{Q\in\mathbb{C}^{3}:Q_{1}^{2}+Q_{2}^{2}+Q_{3}^{2}=0\}$.

**Proposition (singularity).** $\mathcal C$ is an irreducible affine surface of complex dimension $2$ with an isolated singularity at $0$ and is smooth away from $0$. Its projectivisation
$$
C=\{[Q_{1}:Q_{2}:Q_{3}]\in\mathbb{CP}^{2}:Q_{1}^{2}+Q_{2}^{2}+Q_{3}^{2}=0\}
$$
is a smooth conic in $\mathbb{CP}^{2}$.

*Proof.* The gradient of $B$ is $2(Q_{1},Q_{2},Q_{3})$, vanishing only at $0$; the cone is the affine cone over $C$ with vertex $0$. The gradient condition on $C$ in $\mathbb{CP}^{2}$ is the same, so $C$ is smooth; the complex quadratic form of rank $3$ gives a nondegenerate conic.

**Proposition (the conic is $\mathbb{CP}^{1}$).** The conic $C$ is isomorphic to $\mathbb{CP}^{1}$.

*Proof.* Put $X=Q_{1}+iQ_{2}$, $Y=Q_{1}-iQ_{2}$, $Z=Q_{3}$; the equation becomes $XY+Z^{2}=0$. The map $\mathbb{CP}^{1}\to C$, $[s:t]\mapsto[s^{2}-t^{2}:i(s^{2}+t^{2}):2st]$ in the coordinates $(Q_{1},Q_{2},Q_{3})$, is a biholomorphism; equivalently, a smooth conic in $\mathbb{CP}^{2}$ is a rational curve of degree $2$.

## The Real Picture

**Over $\mathbb{R}$ the form is positive definite, so the real cone is only the origin; the complex cone is the cone over $C$.**

**Proposition.** The real points of $\mathcal C$ are $\{0\}$. The complex cone consists of the origin and the union of the complex lines $\mathbb C v$ for $v\in\mathcal C\setminus\{0\}$; the isotropic lines form the conic $C\cong\mathbb{CP}^{1}$.

*Proof.* For real $x_{1},x_{2},x_{3}$ the sum of squares $x_{1}^{2}+x_{2}^{2}+x_{3}^{2}$ vanishes only at $0$; over $\mathbb C$ there are nonzero solutions such as $(1,i,0)$. Each nonzero solution spans a complex line contained in $\mathcal C$ because $B$ is homogeneous of degree $2$.

**Remark (comparison with the split algebras).** The null quadric of the split-complex numbers is $a^{2}-b^{2}=0$, a pair of real lines; the null quadric of the split-quaternions is $q\bar q=0$, a real cone with many isotropic directions. The complex quadric $\mathcal C$ is the complexification of the definite real form, and its projectivisation is the smooth conic $C$.

## Summary

- $\mathcal C=\{Q:Q_{1}^{2}+Q_{2}^{2}+Q_{3}^{2}=0\}$ is an irreducible surface with an isolated singularity at $0$, smooth away from $0$.
- Its projectivisation is the smooth conic $C\subset\mathbb{CP}^{2}$, isomorphic to $\mathbb{CP}^{1}$.
- Over $\mathbb{R}$ the cone is only $\{0\}$; over $\mathbb{C}$ it is the cone over $C$.
- The definite real form contrasts with the indefinite null quadrics of the split-complex and split-quaternion algebras.

## Further Reading

- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c3.html), for $B$.
- [The Complex Projective Space $\mathbb{CP}^{2}$](the-complex-projective-space-cp2.html), for the plane of the conic.
- [The Quadrics of $\mathbb{C}^{3}$ and the Segre Embedding](the-quadrics-of-c3-and-the-segre-embedding.html), for the rank stratification.
- [The Biquaternion Discriminant and the Bilinear Form on $\mathbb{C}^{3}$](the-biquaternion-discriminant-and-the-bilinear-form-on-c3.html), for the biquaternion reading of the cone as the discriminant cone.
- *Quadrics*, for the general theory.
