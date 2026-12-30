# __The Dual-Quaternion Iterated Function Systems__

## Introduction

An iterated function system in the dual quaternion algebra is a finite family of contractions in the Euclidean metric. This article describes the contractions, the self-similar attractors, compatibility with the tangent structure and the failure of the open set condition at the radical.

## Contractions and Attractors

**Definition.** An **iterated function system** in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is a finite family of maps $F_i:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ of the form
$$
F_i(q)=A_iqB_i+C_i,\qquad A_i,B_i,C_i\in \mathbb{C}_{\mathrm{dln}}\mathbb{H},
$$
with Lipschitz constant $\|A_i\|_{\mathbb{R}}\|B_i\|_{\mathbb{R}}<1$.

**Proposition.** The maps $F_i$ are contractions with respect to the Euclidean metric, and the Hutchinson attractor
$$
K=\bigcup_iF_i(K)
$$
exists, is unique, compact and is the limit of the iteration $K_{n+1}=\bigcup_iF_i(K_n)$ from any compact initial set.

*Proof.* The Lipschitz constant of $q\mapsto AqB$ is at most $\|A\|\|B\|$; a finite union of contractions is a contraction on the Hausdorff metric, and the Hutchinson theorem gives existence and uniqueness.

**Proposition.** The dual-number norm and the modulus are not metrics on the whole algebra (their kernel is the radical), so the contraction hypothesis must be stated in the Euclidean metric; the maps act on the radical by the linear part.

*Proof.* The pseudo-metric $d_0$ vanishes on $\varepsilon\mathbb{H}$; a fixed point can move inside a fibre without being detected by $d_0$.

## Compatibility with the Tangent Structure

**Proposition.** The maps that preserve the projection to $\mathbb{H}$ have the form
$$
F(q_0+\varepsilon q_1)=\phi(q_0)+\varepsilon\bigl(\mathrm{d}\phi_{q_0}(q_1)+\psi(q_0)\bigr),
$$
where $\phi$ is an affine contraction of $\mathbb{H}$, $\mathrm{d}\phi$ its derivative, and $\psi:\mathbb{H}\to\mathbb{H}$ is a translation field; these are the maps compatible with the tangent structure.

*Proof.* Preservation of the projection means $F(q)_0=\phi(q_0)$; the dual part is linear in $q_1$ with coefficient the derivative of $\phi$ and an affine term $\psi$.

**Corollary.** For such a system, the attractor projects onto the attractor of the system $\{\phi_i\}$ in $\mathbb{H}$; the fibre over each point is governed by a bounded affine cocycle.

*Proof.* The primary part iterates by the quaternion maps $\phi_i$; the dual part obeys the linearised iteration with the same symbolic sequence.

## The Open Set Condition at the Radical

**Proposition.** The open set condition can fail at the radical: if two images $F_i(U)$ and $F_j(U)$ intersect in a set that meets $\varepsilon\mathbb{H}$, the intersections cannot be separated by the Euclidean open sets of the standard condition because the radical is a common direction of the tangent fibres.

*Proof.* Near the radical the maps have derivatives with block triangular form; two contractions with the same primary derivative can have overlapping images in the dual direction while their primary images overlap only at the boundary; the Euclidean open set condition fails to separate the dual directions.

**Proposition.** The attractors compatible with the tangent structure are unions over the primary symbolic dynamics of fibres; when the cocycle is uniformly contracting the fibre is a singleton and the attractor is the graph of a continuous function over the quaternion attractor.

*Proof.* For each symbolic sequence the dual iteration is a contraction with a unique bounded solution; continuity follows from the contraction estimate.

## Summary

An iterated function system of affine contractions $F_i(q)=A_iqB_i+C_i$ has a compact self-similar attractor. The systems compatible with the tangent structure have the form $\phi(q_0)+\varepsilon(\mathrm{d}\phi_{q_0}(q_1)+\psi(q_0))$, project onto quaternion attractors and have fibres given by bounded affine cocycles. The open set condition fails at the radical when primary images overlap; under uniform contraction the attractor is a graph over the quaternion attractor.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $F_i(q)=A_iqB_i+C_i$ | Affine contraction |
| $\phi(q_0)+\varepsilon(\mathrm{d}\phi_{q_0}(q_1)+\psi(q_0))$ | Tangent-compatible map |
| $K=\bigcup_iF_i(K)$ | Attractor |

## Further Reading

- John E. Hutchinson, *Fractals and Self-Similarity* (Indiana University Mathematics Journal, 1981).
- Michael F. Barnsley, *Fractals Everywhere* (Academic Press, 1988).
