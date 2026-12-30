# __The Dual-Quaternion Julia Sets__

## Introduction

The filled Julia set of a dual-quaternion quadratic polynomial is defined by boundedness of the full orbit in the Euclidean norm; the Julia set is its boundary. This article describes the projection to the quaternion Julia set, the tangent dynamics on the fibres and the slices.

## Definitions and Projection

**Definition.** For $f_c(z)=z^2+c$ with $c\in \mathbb{C}_{\mathrm{dln}}\mathbb{H}$, the **filled Julia set** is
$$
K_c=\{z\in \mathbb{C}_{\mathrm{dln}}\mathbb{H}:\{f_c^n(z)\}_{n\ge0}\text{ is bounded in }\|z\|_{\mathbb{R}}\},
$$
and the **Julia set** is $J_c=\partial K_c$.

**Proposition.** Under the primary projection $\pi(z)=\operatorname{Re}_{\mathbb{H}}(z)=a$, the image of $K_c$ is contained in the quaternion filled Julia set $K_{c_0}$:
$$
\pi(K_c)\subseteq K_{c_0}.
$$

*Proof.* If $(a_n)$ is the primary orbit and $z\in K_c$, then $a_n$ is bounded because $\|z\|^2=|a|^2+|b|^2$ is bounded; hence $a_0\in K_{c_0}$.

**Proposition.** For $c_1=0$, every $a_0\in K_{c_0}$ has the point $a_0$ (with $b_0=0$) in $K_c$; hence $\pi(K_c)=K_{c_0}$.

*Proof.* If $b_0=0$ and $c_1=0$, the recursion gives $b_n=0$ for all $n$; boundedness is that of the quaternion orbit.

## Fibres and Tangent Dynamics

**Theorem.** For fixed $a_0$ with bounded primary orbit $(a_n)$, the fibre
$$
K_c(a_0)=\{b_0\in\mathbb{H}:(a_0,b_0)\in K_c\}
$$
is the set of initial vectors for which the affine cocycle
$$
b_{n+1}=D_a(a_n)b_n+c_1
$$
remains bounded. It is closed and invariant under the fibre recurrence.

*Proof.* The recurrence is linear-affine in $b_0$; boundedness of the orbit is a countable intersection of closed conditions, hence closed, and the recurrence maps the fibre into itself.

**Proposition.** If the primary orbit is uniformly contracting, the affine cocycle has a unique bounded solution and the fibre is a singleton; if the cocycle is uniformly expanding, the fibre is empty or a singleton; if the cocycle is neutral, the fibre can be an affine subspace.

*Proof.* For a uniformly contracting linear cocycle the affine fixed point is unique; for a uniformly expanding cocycle the bounded sets are at most one; for the neutral case the boundedness condition is linear and defines an affine subspace.

**Proposition.** The tangent vector $b$ to the primary orbit obeys the linearised dynamics: along a primary orbit $a_n$, the pair $(a_n,b_n)$ is the value and derivative of the quaternion quadratic iteration.

*Proof.* The dual component recurrence is precisely $b_{n+1}=D_a(a_n)b_n+c_1$, the derivative of the primary recurrence in the direction $b_n$.

## Slices

**Definition.** A **slice** of the Julia set is the intersection with an affine subspace of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ of real dimension two (complex slice) or four (quaternion slice).

**Proposition.** The slices through the primary plane $b=0$ give the quaternion Julia set at $c_1=0$; the slices with fixed $a$ give the fibre sets $K_c(a)$; the pictures depend on the slice, and no single slice determines the full set.

*Proof.* The primary plane slice is the square of the quaternion quadratic family when $c_1=0$; the fixed-$a$ slice is the fibre described above.

## Summary

The filled Julia set of the dual-quaternion quadratic map projects into the quaternion filled Julia set, with equality when $c_1=0$; the fibre over a bounded primary orbit is the boundedness set of the linear cocycle $b_{n+1}=D_a(a_n)b_n+c_1$, a closed invariant set whose hyperbolic fibres are singletons or empty and whose neutral fibres can be affine subspaces. Slices through the primary plane recover the quaternion Julia set, while fixed-primary slices see the fibre dynamics.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $K_c$, $J_c$ | Filled Julia and Julia sets |
| $\pi(z)=a$ | Primary projection |
| $D_a(a_n)$ | Derivative cocycle |
| $K_c(a_0)$ | Fibre over $a_0$ |

## Further Reading

- John Milnor, *Dynamics in One Complex Variable* (Princeton University Press, 2006).
- John Conway and Derek Smith, *On Quaternions and Octonions* (A K Peters, 2003).
