# __The Forms and Norms of the Two Sectors Compared__

## Introduction

On each sector the algebra carries the two restrictions $N^{\pm}$ and $H^{\pm}$, and when the extra structure exists it carries the two companions $P$ and $\mathrm{Kr}_{J_0}$. This article collects the restrictions and their polar forms, states the conditions under which a companion collapses to a restriction up to sign, and records the biquaternion and matrix instances of the collapse. The general theory assumes only $(N,H)$; the companions are named where the cyclic trace or the fundamental symmetry exists. The restriction of a form to a single sector is [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html); the inertias are [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html); the biquaternion table is [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $N$ is non-degenerate and $H$ is positive definite. The polar form of a quadratic form $q$ is $b_q(x,y)=\tfrac12(q(x+y)-q(x)-q(y))$; the restrictions to $A^{\pm}$ are $N^{\pm},H^{\pm}$ and their polar forms $b_N^{\pm},b_H^{\pm}$. Under (trace) the companion is $P(x,y)=\tau(xy)$; under (fs) the companion is $\mathrm{Kr}_{J_0}(x,y)=H(J_0x,y)$.

## The Restrictions and their Polar Forms

**Proposition (restriction of the polar form).** For $x,y\in A^{\pm}$,
$$
b_{N^{\pm}}(x,y)=b_N(x,y),\qquad b_{H^{\pm}}(x,y)=b_H(x,y).
$$
The restriction of a quadratic form is a quadratic form on the subspace, and its polar form is the restriction of the polar form.

*Proof.* The polarisation formula uses only the vector-space structure and the restriction, so it commutes with restriction; the equivalence of the quadratic and bilinear descriptions is [Quadratic Forms and Polarisation](quadratic-forms-and-polarisation.html).

**Proposition (non-degeneracy).** $H^{\pm}$ is positive definite and non-degenerate of inertia $(\dim A^{\pm},0)$. The radical of $N^{\pm}$ is
$$
\operatorname{rad}(N^{\pm})=\{x\in A^{\pm}:b_N(x,y)=0\ \text{for all}\ y\in A^{\pm}\}=A^{\pm}\cap(A^{\pm})^{\perp_N}.
$$
If (N-iso) holds and $N$ is real-valued, then $N^{\pm}$ is non-degenerate and $A=A^{+}\oplus_N A^{-}$; without the invariance the radical can be non-zero even when $N$ is non-degenerate on $A$.

*Proof.* The positive definite restriction is non-degenerate. The radical formula is the definition. The non-degeneracy under (N-iso) is the orthogonal decomposition of [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html).

**The four forms on each sector.** When (trace) and (fs) are both in force there are four forms on $A$, and each restricts to each sector:
$$
N^{\pm}=N|_{A^{\pm}},\qquad H^{\pm}=H|_{A^{\pm}},\qquad P^{\pm}=P|_{A^{\pm}},\qquad \mathrm{Kr}^{\pm}=\mathrm{Kr}_{J_0}|_{A^{\pm}}.
$$
The first two are the restrictions of the standing setting; the last two are companions and are present only under (trace) and (fs).

## The Companion $P$

**Proposition (symmetry of $P$).** Under (trace), $P(x,y)=\tau(xy)$ is a symmetric bilinear form on $A$: $P(x,y)=P(y,x)$ for all $x,y\in A$. On each sector its quadratic value is $P(x)=\tau(x^{2})$.

*Proof.* $P(y,x)=\tau(yx)=\tau(xy)=P(x,y)$ by cyclicity; bilinearity is clear; the quadratic value is the diagonal.

**Proposition (the collapse $P=\pm H$ on a sector).** Suppose $\tau$ is a real-valued cyclic functional with $\tau(\sigma z)=\tau(z)$ for all $z\in A$, and suppose $H$ is given by
$$
H(x,y)=\tau\bigl(x\,\sigma(y)\bigr),\qquad x,y\in A.
$$
Then $H$ is symmetric; if it is positive definite, then
$$
P^{+}=H^{+}\quad\text{on }A^{+},\qquad P^{-}=-H^{-}\quad\text{on }A^{-}.
$$
Conversely, on a sector $A^{s}$ with $s=+1$ or $-1$ (so that $\sigma(y)=sy$), $P(x,y)=s\,H(x,y)$ holds for all $x,y\in A^{s}$ exactly when $H(x,y)=\tau(x\sigma(y))$ there.

*Proof.* Symmetry: using $\tau\circ\sigma=\tau$ and cyclicity,
$$
H(y,x)=\tau(y\sigma(x))=\tau(\sigma(x)y)=\tau(\sigma(\sigma(x)y))=\tau(\sigma(y)x)=\tau(x\sigma(y))=H(x,y).
$$
For $x,y\in A^{+}$ we have $\sigma(y)=y$, so $H(x,y)=\tau(xy)=P(x,y)$. For $x,y\in A^{-}$ we have $\sigma(y)=-y$, so $H(x,y)=-\tau(xy)=-P(x,y)$. The converse is the same computation read backwards.

The identity $P=\pm H$ is therefore not a general theorem: it is the statement that $H$ is the form associated with the cyclic functional $\tau$ by the involution. It holds with signs $+$ on $A^{+}$ and $-$ on $A^{-}$ in the matrix algebras and in the biquaternion algebra; in the split quaternion algebra the natural Hilbert–Schmidt form is not of this shape and $P$ is the trace (Killing-type) form on $A^{-}$, distinct from $\pm H$.

**The matrix instance.** For $A=M_n(\mathbb R)$ with $\sigma=\mathsf T$ and $H(X,Y)=\operatorname{tr}(XY^{\mathsf T})$, take $\tau=\operatorname{tr}$. Then $\tau(\sigma X)=\tau(X)$ and $H(X,Y)=\tau(X\sigma(Y))$. Hence $P=H$ on the symmetric matrices $A^{+}$ and $P=-H$ on the skew matrices $A^{-}$; on $A^{-}=\mathfrak{so}(n)$, the form $N=\operatorname{tr}(X^{2})$ is negative definite. For $A=M_n(\mathbb C)$ with the conjugate transpose, $\tau=\operatorname{Re}\operatorname{tr}$ and $H(X,Y)=\operatorname{Re}\operatorname{tr}(XY^{*})$ give the same sign pattern: $P=H$ on the Hermitian matrices and $P=-H$ on the skew-Hermitian matrices.

## The Companion $\mathrm{Kr}_{J_0}$

**Proposition (the companion form).** Under (fs), $\mathrm{Kr}_{J_0}(x,y)=H(J_0x,y)$ is a symmetric bilinear form on $A$; its inertia is $(p_0,q_0)$, where $p_0$ and $q_0$ are the dimensions of the $+1$ and $-1$ eigenspaces of $J_0$. On each sector its quadratic value is $\mathrm{Kr}_{J_0}(x)=H(J_0x,x)$.

*Proof.* Symmetry: $H(J_0x,y)=H(x,J_0y)=H(J_0y,x)$ because $J_0$ is $H$-self-adjoint. The inertia statement is [The Krein Form and the Fundamental Symmetry](the-krein-form-and-the-fundamental-symmetry.html); the eigenspace decomposition is $A=\ker(J_0-\mathrm{id})\oplus\ker(J_0+\mathrm{id})$ with the two spaces $H$-orthogonal.

**Proposition (the collapse $\mathrm{Kr}_{J_0}=\pm N$ on a sector).** Let (fs) hold. On a sector $A^{s}$ the identity
$$
\mathrm{Kr}_{J_0}=\varepsilon_s N\quad\text{on }A^{s}\quad (\varepsilon_s\in\{\pm1\})
$$
holds exactly when
$$
N(x,y)=\varepsilon_s H(J_0x,y)\qquad\text{for all }x,y\in A^{s},
$$
that is, exactly when the restriction of $N$ is the pull-back of $H$ by $J_0$ with the sign $\varepsilon_s$. Whether the sign is $+1$ or $-1$ is a property of the pair $(H,J_0,N)$ on that sector; for example, in the biquaternion algebra the fundamental symmetry ${}^{\natural}$ preserves each sector and is an $N$-isometry on each sector, while the sign is $+1$ on $\mathbb B_\Psi$ and $-1$ on $\mathbb B_\Phi$.

*Proof.* The identity of quadratic forms is the stated identity of their polar forms; the second assertion follows by polarising $N(J_0x)=N(x)$ and comparing.

In the biquaternion instance $J_0={}^{\natural}$ (quaternionic conjugation, which is not the sector involution ${}^{*}$), and the signs are opposite on the two sectors: $\mathrm{Kr}=N$ on $\mathbb B_\Psi$ and $\mathrm{Kr}=-N$ on $\mathbb B_\Phi$. Thus the fourth form is not independent of the norm on the sectors of that algebra; it is independent on the full complex algebra, where it has its own isometry group and null cone.

## The Null Sets and the Common Zero Set

For a quadratic form $q$ on a sector, its **null set** is $\{x\in A^{s}:q(x)=0\}$. The null set of $H^{\pm}$ is $\{0\}$ because $H$ is positive definite. The null set of $N^{\pm}$ is the sector's null cone when $N$ is real-valued, and the zero set of a complex quadratic form when $N$ is complex-valued; the latter contains $0$ and can contain non-zero elements on both sectors. The common zero set of $N^{\pm}$ and $H^{\pm}$ is always $\{0\}$ because $H$ is positive definite. The common zero set of the three forms $N^{\pm}$, $P^{\pm}$ and $\mathrm{Kr}^{\pm}$ (when $P$ and $\mathrm{Kr}$ exist, and without imposing $H=0$) contains $\{0\}$; it is $\{0\}$ whenever $P=\pm H$ on the sector (then $P(x)=0$ forces $H(x)=0$, hence $x=0$), and it can be larger when the companions have their own zero directions. In the biquaternion instance the common zero set of $N$, $P$ and $\mathrm{Kr}$ is $\{0\}$ on each sector because $P=\pm H$ there.

## The Biquaternion Table

On $\mathbb B$ the four forms are $H$, $P$, $N$, $\mathrm{Kr}$; on each sector the table of quadratic values and signs is

| form | on $\mathbb B_\Psi$ | on $\mathbb B_\Phi$ |
|---|---|---|
| $H$ | $q_t{}^2+\lvert\vec q'\rvert^{2}$ | $q'_t{}^2+\lvert\vec q\rvert^{2}$ |
| $P$ | $q_t{}^2+\lvert\vec q'\rvert^{2}=H$ | $-q'_t{}^2-\lvert\vec q\rvert^{2}=-H$ |
| $N$ | $q_t{}^2-\lvert\vec q'\rvert^{2}$ | $-q'_t{}^2+\lvert\vec q\rvert^{2}$ |
| $\mathrm{Kr}$ | $q_t{}^2-\lvert\vec q'\rvert^{2}=N$ | $q'_t{}^2-\lvert\vec q\rvert^{2}=-N$ |

So $P=H$ and $\mathrm{Kr}=N$ on $\mathbb B_\Psi$, while $P=-H$ and $\mathrm{Kr}=-N$ on $\mathbb B_\Phi$. The inertias are $H:(4,0)$ on both sectors, $P:(4,0)$ on $\mathbb B_\Psi$ and $(0,4)$ on $\mathbb B_\Phi$, $N:(1,3)$ on $\mathbb B_\Psi$ and $(3,1)$ on $\mathbb B_\Phi$, $\mathrm{Kr}:(1,3)$ on both. In this table the cyclic functional of $P$ is the normalised one $\tau_0=\mathrm{Sc}=\tfrac12\tau_{\mathrm{red}}$, so that $H(x,y)=\tau_0(x\sigma(y))$ and the collapse proposition applies with $\tau_0$; the reduced trace coefficient of the quadratic is the trace $\tau_{\mathrm{red}}=2\,\mathrm{Sc}$. Equivalently $H(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ is one half of the Hilbert–Schmidt form $\operatorname{Re}\operatorname{tr}(X_1X_2^{*})$ of the $M_2(\mathbb C)$ instance above, where the cyclic functional paired with $H$ is $\tau=\operatorname{Re}\operatorname{tr}$. The general theory keeps the two involutions ${}^{*}$ (the sector involution) and ${}^{\natural}$ (the fundamental symmetry) separate; the collapse is a property of the quadratic algebra and is not assumed in the general statements.

## Summary

The restrictions $N^{\pm}$ and $H^{\pm}$ carry the restricted polar forms; $H^{\pm}$ is positive definite and non-degenerate, and $N^{\pm}$ is non-degenerate when $\sigma$ is an isometry of a real-valued $N$. The companion $P(x,y)=\tau(xy)$ is symmetric and satisfies $P^{+}=H^{+}$ and $P^{-}=-H^{-}$ exactly when $H(x,y)=\tau(x\sigma(y))$; the companion $\mathrm{Kr}_{J_0}=H(J_0\cdot,\cdot)$ satisfies $\mathrm{Kr}=\pm N$ on a sector exactly when the restriction of $N$ is the pull-back of $H$ by $J_0$ with that sign. In the biquaternion instance $P=H$ and $\mathrm{Kr}=N$ on $\mathbb B_\Psi$, $P=-H$ and $\mathrm{Kr}=-N$ on $\mathbb B_\Phi$. The common zero set of $N^{\pm}$ and $H^{\pm}$ is $\{0\}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $N^{\pm},H^{\pm}$ | restrictions of $N,H$ to $A^{\pm}$ |
| $P(x,y)=\tau(xy)$ | the companion of a cyclic functional |
| $\mathrm{Kr}_{J_0}(x,y)=H(J_0x,y)$ | the Krein companion of a fundamental symmetry |
| $\operatorname{rad}(N^{\pm})$ | radical of $N^{\pm}$ |
| $\varepsilon_s$ | sign in $\mathrm{Kr}=\varepsilon_sN$ on the sector $A^{s}$ |

## Further Reading

- [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html). The restrictions to $A^{-}$ and their radicals.
- [The Definite and Indefinite Forms of a Material Sector](the-definite-and-indefinite-forms-of-a-material-sector.html). The two forms and the sign table.
- [The Krein Form and the Fundamental Symmetry](the-krein-form-and-the-fundamental-symmetry.html). The companion $\mathrm{Kr}_{J_0}$ and the biquaternion instance.
- [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html). The orthogonal decomposition.
- [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html). The inertias.
- [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html). The biquaternion table.
