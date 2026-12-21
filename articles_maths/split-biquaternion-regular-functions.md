
# __Split-Biquaternion Regular Functions__

## Introduction

This article studies **regular** (equivalently **monogenic**) split-biquaternion-valued functions, that is, the solutions of the first-order system $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ defined by the split biquaternion Cauchy–Riemann operator on a four-dimensional real subspace. It follows *Split-Biquaternion Analysis*, where the operator and its conjugate are constructed, and it records the system of equations, the examples, the harmonicity and factorization of the d'Alembertian, the role of the zero divisors, and the relations to the biquaternion regular functions and to Clifford analysis. The treatment is purely mathematical; no physical interpretation is used, and the operator is only ever called the **Cauchy–Riemann operator**, never by any older name.

Throughout, $\tilde{Q} = \sum_{\mu\in\{t,x,y,z\}} Q_\mu e_\mu$ with $Q_\mu = q_\mu + jq'_\mu \in \mathbb{C}_{\mathrm{spl}}$, the invertibles satisfy $e_t = 1$, $\vec e_x^2 = \vec e_y^2 = \vec e_z^2 = -e_t$ and $\vec e_x \vec e_y = \vec e_z$, and $j$ is the central split complex unit with $j^2 = +e_t$. On a four-dimensional real subspace $V \subset \mathbb{B}_{\mathrm{spl}}$ with real coordinates $Q_t,Q_x,Q_y,Q_z$ we write $\partial/\partial Q_\mu = \partial/\partial Q_\mu$.

## The Variable and Its Structure

A **complex structure** on a real vector space is a real-linear map $J$ with $J^2 = -\mathrm{id}$. The split biquaternion algebra carries the two commuting structures

$$
J_j(\tilde{Q}) = j\tilde{Q} , \qquad J_1(\tilde{Q}) = \vec e_x\tilde{Q} ,
$$

but they are not interchangeable: $J_j$ is the coefficient structure and it does not complexify the algebra, since $j^2 = +e_t$ and the coefficients lie in the split complex algebra $\mathbb{C}_{\mathrm{spl}}$. The genuinely complex structure is $J_1$, which complexifies the plane spanned by $e_t, \vec e_x$ and singles out the commutative subalgebra

$$
\mathbb{C}_{\mathrm{spl}}[\vec e_x] = \{a e_t + b \vec e_x : a, b \in \mathbb{C}_{\mathrm{spl}}\} \cong \mathbb{C}_{\mathrm{spl}} \otimes \mathbb{C} ,
$$

in which $\vec e_x$ is the imaginary unit. Restricting to real coefficients, the subalgebra $\mathbb{R}[\vec e_x] = \mathrm{span}_{\mathbb{R}}\{e_t, \vec e_x\} \cong \mathbb{C}$ is the classical complex plane of quaternionic analysis.

## The Cauchy–Riemann Operator and Its Conjugate

**Definition.** The **split biquaternion Cauchy–Riemann operator** on $V$ and its **quaternion conjugate** are

$$
\tilde\nabla_\Phi = \sum_{\mu\in\{t,x,y,z\}} e_\mu \frac{\partial}{\partial Q_\mu} , \qquad (\tilde\nabla_\Phi)^{\natural} = e_t \frac{\partial}{\partial Q_t} - \sum_{k=1}^{3} \vec e_k \frac{\partial}{\partial Q_k} .
$$

On the quaternion subspace $\mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$ this is the quaternion Cauchy–Riemann operator of Fueter's theory; on the full algebra it acts coefficientwise, and on the idempotent decomposition it splits as

$$
\tilde\nabla_\Phi F_{\mathrm{fn}} = \left(\tilde\nabla_\Phi F_{\mathrm{fn},+}\right)\tilde\Pi_{\mathrm{id},++} + \left(\tilde\nabla_\Phi F_{\mathrm{fn},-}\right)\tilde\Pi_{\mathrm{id},--} ,
$$

where on the right $\tilde\nabla_\Phi$ is the quaternion operator acting on each idempotent component.

**Theorem.** The operator factors the scalar d'Alembertian:

$$
\boxed{\;
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = \Box_\Phi := \left(\partial^2/\partial Q_t^2 + \partial^2/\partial Q_x^2 + \partial^2/\partial Q_y^2 + \partial^2/\partial Q_z^2\right) e_t
\;}.
$$

**Proof.** The invertibles satisfy $e_\mu e_\nu^{\natural} + e_\nu e_\mu^{\natural} = 2\delta_{\mu\nu}e_t$, so the cross terms cancel in the product, leaving the sum of the second derivatives.

The operator $\tilde\nabla_\Phi$ is the first-order operator whose fundamental solution is the Cauchy kernel; it must not be confused with $\tilde\nabla_\Phi^2 = (\partial^2/\partial Q_t^2-\Delta_\Phi) + 2\sum_k \vec e_k\partial^2/(\partial Q_t\,\partial Q_k)$, which is split-biquaternion-valued and is not the d'Alembertian.

## Regular Functions and the System of Equations

**Definition.** Let $\Omega$ be open in $V$ and let $F_{\mathrm{fn}} : \Omega \to \mathbb{B}_{\mathrm{spl}}$ be continuously differentiable. Then $F_{\mathrm{fn}}$ is **left-regular** if $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ on $\Omega$, and **right-regular** if $F_{\mathrm{fn}}\tilde\nabla_\Phi = 0$ on $\Omega$. A function regular with respect to $(\tilde\nabla_\Phi)^{\natural}$ is **anti-regular**.

**Convention.** In this category **regular** without qualification means **left-regular**, $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$; the operator inverted in the integral theory is the first-order operator $\tilde\nabla_\Phi$, not $\Box_\Phi$ and not $\tilde\nabla_\Phi^2$.

**Theorem (regularity system).** Writing $F_{\mathrm{fn}} = F_0 + \vec F$ with $\vec F = F_1\vec e_x + F_2\vec e_y + F_3\vec e_z$, the function $F_{\mathrm{fn}}$ is left-regular if and only if

$$
\boxed{\;
\partial/\partial Q_t F_0 = \mathrm{div}\,\vec F , \qquad \partial/\partial Q_t\vec F + \mathrm{grad}\,F_0 + \mathrm{rot}\,\vec F = 0
\;},
$$

a system of four first-order equations coupling the scalar part $F_0$ to the vector part $\vec F$.

**Proof.** Expanding $\tilde\nabla_\Phi F_{\mathrm{fn}} = \sum_\mu\sum_\nu (\partial/\partial Q_\mu F_\nu)e_\mu e_\nu$ and separating the scalar and vector parts of the quaternion product gives the displayed system, the same computation as for the quaternions (see *Split-Biquaternion Analysis*).

On the quaternion subspace, where the coefficients are real, the principal symbol $s(\zeta) = \sum_\mu \zeta_\mu e_\mu$ satisfies $s(\zeta)s^{\natural}(\zeta) = |\zeta|^2 e_t$, so the system is elliptic and its regular functions are real-analytic. On an indefinite four-dimensional subspace, where the coordinate along the split direction enters the symbol with the opposite sign, the principal symbol degenerates on the null cone and the system is no longer elliptic.

## Examples and Basic Properties

**Constants.** A constant $F_{\mathrm{fn}} = \tilde{Q}_3$ is regular on any subspace, and the constants form an eight-dimensional real space of regular functions.

**Powers of a single-plane variable.** On the quaternion subspace, with $A = Q_t + Q_x \vec e_x$, every classical holomorphic function of $A$, extended by constancy in $Q_y, Q_z$, is regular; in particular $\tilde\nabla_\Phi A = e_t e_t + \vec e_x \vec e_x = 0$.

**The coordinate function is not regular.** $\tilde\nabla_\Phi\tilde{Q} = \sum_\mu e_\mu e_\mu = e_t - 3e_t = -2e_t \neq 0$, so the identity function is not regular, in contrast with the complex case.

**The Cauchy kernel.** On the quaternion subspace $\mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$, which is a division algebra, the function

$$
G_{\mathrm{fn}}(\tilde{Q}) = \frac{\tilde{Q}^{\natural}}{\|\tilde{Q}\|^4}
$$

is regular for $\tilde{Q} \neq 0$ and is the fundamental solution of $\tilde\nabla_\Phi$; the proof uses $\tilde{Q}^{\natural}\tilde{Q} = \|\tilde{Q}\|^2 e_t$ and therefore needs the real coefficients of that subspace. On the full algebra, where the coefficients lie in $\mathbb{C}_{\mathrm{spl}}$, this identity fails because the coefficient part of $\tilde{Q}^{\natural}\tilde{Q}$ is $\langle\tilde{Q}\rangle_{\natural}$, a split complex number rather than a positive real one.

**Closure.** Regular functions are closed under addition and under right multiplication by constants, $\tilde\nabla_\Phi(F_{\mathrm{fn}}\tilde{Q}_3) = (\tilde\nabla_\Phi F_{\mathrm{fn}})\tilde{Q}_3 = 0$; they are stable under right multiplication by constants but not under left multiplication, because left multiplication by a general constant does not commute past the units.

## Harmonicity and the Factorization of the Laplacian

**Theorem.** Every left-regular function is harmonic for the d'Alembertian:

$$
\boxed{\;
\Box_\Phi F_{\mathrm{fn}} = (\tilde\nabla_\Phi)^{\natural}\left(\tilde\nabla_\Phi F_{\mathrm{fn}}\right) = 0 , \qquad \Box_\Phi = \left(\partial^2/\partial Q_t^2 + \partial^2/\partial Q_x^2 + \partial^2/\partial Q_y^2 + \partial^2/\partial Q_z^2\right)e_t
\;}.
$$

**Proof.** Apply $(\tilde\nabla_\Phi)^{\natural}$ to $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ and use the factorization.

The converse fails: $Q_t$ is harmonic but $\tilde\nabla_\Phi Q_t = e_t \neq 0$. On the quaternion subspace the d'Alembertian is the ordinary Laplacian in four real variables, so every regular function there is harmonic in the classical sense; on an indefinite subspace it is a wave operator, and the elliptic tools of the complex theory — the mean value property, the maximum principle and Liouville's theorem — are not available.

**Corollary.** The idempotent components of a regular function are separately regular, $\tilde\nabla_\Phi F_{\mathrm{fn},\pm} = 0$, and hence separately harmonic; regularity on the full algebra is thus the pair of quaternionic regularities, and the theory splits along the two halves. This is the analytic form of the algebra decomposition, and it is a genuine difference from the biquaternion case, where the algebra is simple and no such splitting exists.

## The Role of the Zero Divisors

In the complex theory the variable ranges over a field and every nonzero element is invertible; in the split biquaternion algebra this fails, and every failure of the complex analogy on the full algebra is traceable to the zero divisors.

**The inverse is local.** The naive quotient $\tilde{Q}_1/\tilde{Q}_2 = \tilde{Q}_1\tilde{Q}_2^{\natural}\langle\tilde{Q}_2\rangle_{\natural}^{-1}$ requires $\langle\tilde{Q}_2\rangle_{\natural}$ to be an invertible element of $\mathbb{C}_{\mathrm{spl}}$, that is requires $\tilde{Q}_2$ to lie off the zero divisor locus $Z = \mathbb{H}\tilde\Pi_{\mathrm{id},++}\cup\mathbb{H}\tilde\Pi_{\mathrm{id},--}$, the union of the two four-dimensional ideals. On $Z$ there is no inverse and no difference quotient, and since $Z$ has dimension four rather than being a hypersurface, the naive definition of differentiability with respect to the variable fails on a positive-dimensional set. This is the reason the standard definition of regularity uses four real variables rather than one algebra variable, exactly as in the biquaternion case.

**The kernel is local.** The Cauchy kernel $G_{\mathrm{fn}} = \tilde{Q}^{\natural}/\|\tilde{Q}\|^4$ is defined off the origin, but its regularity rests on the identity $\tilde{Q}^{\natural}\tilde{Q} = \|\tilde{Q}\|^2 e_t$ which holds only where the coefficients are real. On the full algebra, where $\langle\tilde{Q}\rangle_{\natural}$ is split complex, the corresponding homogeneous kernel is $\tilde{Q}^{\natural}\langle\tilde{Q}\rangle_{\natural}^{-1}$ up to a power, and it is undefined on the zero divisor locus; on an indefinite subspace it is not a fundamental solution, and the characteristic set of the operator is the null cone there.

**The characteristic set.** On an indefinite subspace the principal symbol vanishes on the null cone of the relevant real form, so the operator factors a wave operator there rather than the Laplacian; the null cone is simultaneously the characteristic set, a subset of the zero divisor locus, and the place where the kernel ceases to be regular. Every regular function on the full algebra therefore obeys its equations on the complement of $Z$, and any integral representation must restrict either to the quaternion subspace, where $Z$ is empty, or to domains avoiding $Z$.

## The Relation to the Biquaternion Case and to Clifford Analysis

Restricting to real quaternion-valued functions on the quaternion subspace recovers Fueter's quaternionic analysis in full, since that subspace is a division algebra; the split biquaternion theory is the extension obtained by allowing the coefficients to run over $\mathbb{C}_{\mathrm{spl}}$. The biquaternion case replaces $\mathbb{C}_{\mathrm{spl}}$ by $\mathbb{C}$: the norm there is complex, the zero divisors are the null quadric of an isotropic form and form a hypersurface, and the Cauchy kernel $\tilde{Q}^{\natural}/\|\tilde{Q}\|^4$ is a genuine fundamental solution on the whole algebra off the origin. In the split biquaternion case the split-biquaternion norm is anisotropic and the zero divisors form the union of two linear subspaces, so the singular set of the naive inverse is a union of two four-dimensional subspaces rather than a quadric hypersurface. The regularity system, the harmonicity and the factorization of the d'Alembertian are formally identical in the two cases, since both rest on the same Clifford relation among $e_t,\vec e_x,\vec e_y,\vec e_z$; what differs is the coefficient algebra and hence the invertibility.

The general setting is Clifford analysis. On the subsystem generated by $e_t,\vec e_x,\vec e_y,\vec e_z$ with the negative definite relations, the regular functions are the monogenic functions of the Clifford algebra $\mathrm{Cl}_{0,3}$; allowing the coefficients to be split complex replaces the complex coefficient field by $\mathbb{C}_{\mathrm{spl}}$ and introduces the zero divisors. The bridge between the single-plane and the hypercomplex notions is the Fueter–Sce construction, in which the appropriate power of the Laplacian converts a slice-regular function of one complex variable into a monogenic function of four real variables; for the split biquaternion setting this is treated in *Fueter Theory for Split-Biquaternions*.

## Summary

The split biquaternion Cauchy–Riemann operator $\tilde\nabla_\Phi = \sum_\mu e_\mu\partial/\partial Q_\mu$ and its quaternion conjugate $(\tilde\nabla_\Phi)^{\natural}$ act on a four-dimensional real subspace, factor the scalar d'Alembertian $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = (\partial^2/\partial Q_t^2+\Delta_\Phi)e_t$, and define left-regular and right-regular functions by $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ and $F_{\mathrm{fn}}\tilde\nabla_\Phi = 0$. Regularity is equivalent to the four-equation Cauchy–Riemann–Fueter system coupling the scalar and vector parts through divergence, gradient and curl, which is elliptic on the quaternion subspace and degenerate on the indefinite subspaces, where its characteristic set is the null cone. Every regular function is harmonic, the converse failing already for $Q_t$; and because the algebra is a product of two quaternion algebras, regularity is the pair of quaternionic regularities on the two idempotent components, a splitting that has no counterpart in the simple biquaternion algebra. The zero divisors, which form the union of the two four-dimensional ideals rather than a quadric hypersurface, make the inverse and the difference quotient local, since $\langle\tilde{Q}\rangle_{\natural}$ must be an invertible element of $\mathbb{C}_{\mathrm{spl}}$; they are the analytic obstruction on the full algebra and on the indefinite sectors, while on the quaternion subspace, a division algebra, the Cauchy kernel $\tilde{Q}^{\natural}/\|\tilde{Q}\|^4$ is a genuine regular fundamental solution. The theory recovers Fueter's quaternionic analysis on the quaternion subspace and is the $\mathbb{C}_{\mathrm{spl}}$-coefficient case of Clifford analysis; the transition from single-plane holomorphy is the Fueter–Sce construction.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H} \cong \mathbb{H}\oplus\mathbb{H}$ | Split biquaternion algebra |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | Algebra basis, $e_t = 1$, $\vec e_k^2 = -e_t$ |
| $j$ | Central split complex unit, $j^2 = +e_t$ |
| $V$ | Four-dimensional real subspace with coordinates $Q_t,\dots,Q_z$ |
| $\tilde\nabla_\Phi = \sum_\mu e_\mu\partial/\partial Q_\mu$ | Split biquaternion Cauchy–Riemann operator |
| $(\tilde\nabla_\Phi)^{\natural}$ | Quaternion conjugate of $\tilde\nabla_\Phi$ |
| $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = (\partial^2/\partial Q_t^2+\Delta_\Phi)e_t$ | d'Alembertian, scalar |
| $\tilde\nabla_\Phi^2 = (\partial^2/\partial Q_t^2-\Delta_\Phi) + 2\sum_k \vec e_k\partial^2/(\partial Q_t\,\partial Q_k)$ | Square of the operator, not the d'Alembertian |
| $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ | Left-regular (monogenic) condition |
| $G_{\mathrm{fn}} = \tilde{Q}^{\natural}/\|\tilde{Q}\|^4$ | Cauchy kernel on the quaternion subspace |
| $\|\tilde{Q}\|^2 = \sum_\mu(q_\mu^2+q'{}^2_\mu)$ | Euclidean norm squared |
| $Z = \mathbb{H}\tilde\Pi_{\mathrm{id},++}\cup\mathbb{H}\tilde\Pi_{\mathrm{id},--}$ | Zero divisor locus |
| $\mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$ | Quaternion subspace, a division algebra |

## Further Reading

- R. Fueter, "Die Funktionentheorie der Differentialgleichungen $\Delta_\Phi u = 0$ und $\Delta_\Phi\Delta_\Phi u = 0$ mit vier reellen Variablen", *Commentarii Mathematici Helvetici* 7 (1934), for the origin of the quaternionic regularity system.
- F. Brackx, R. Delanghe and F. Sommen, *Clifford Analysis*, Research Notes in Mathematics 76 (Pitman, 1982), for the Cauchy–Riemann operator, monogenic functions and the Cauchy integral formula.
- Klaus Gürlebeck and Wolfgang Sprößig, *Quaternionic and Clifford Calculus for Physicists and Engineers* (Wiley, 1997), for the componentwise regularity system and its elliptic theory.
- Pertti Lounesto, *Clifford Algebras and Spinors*, 2nd edition (Cambridge University Press, 2001), for the Clifford relation among the units and the factorization of the Laplacian.
