# __The Duo-Complex Bridge: The Three Canonical Forms and Their Tensor Powers (simplified)__

----> <a href="../articles_physics/the-duo-complex-bridge-the-three-canonical-forms-and-their-tensor-powers.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The concurrence of two qubits is the modulus of the tensor square of the alternating form of $\mathbb C^{2}$, evaluated on the state — $C=\lvert\omega\otimes\omega(\Xi_{\mathrm{wfn}},\Xi_{\mathrm{wfn}})\rvert=2\lvert\det c\rvert$ — so that the two-qubit entanglement measure is produced by a form on the one-qubit space with no factor left to adjust, and the three canonical forms $H$, $B$ and $\omega$, each tensoring to answer one question at $n$ factors, are the whole inventory: no fourth form is needed and none is available.

**Symbols:** $Q=(Q_\blacktriangle,Q_\blacktriangledown)\in\mathbb C^{2}$ a duo-complex number, complex dimension two and real dimension four; $H$ the Hermitian form, $g$ its real part (the Euclidean metric), $\operatorname{Im}H$ its imaginary part; $B$ the complex bilinear symmetric form; $\omega$ the complex bilinear alternating (symplectic, determinant) form with $\omega(e_j,e_\imath)=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$; $\tau$ the swap $Q_1\otimes Q_2\mapsto Q_2\otimes Q_1$; $\Xi_{\mathrm{wfn}}=\sum_{i,j}c_{ij}e_i\otimes e_j$ a two-qubit state with coefficient array $c$; $N$ the biquaternion norm $\sum_{i,j}c_{ij}^{2}$; $D=\det c$; $C$ the concurrence; $\delta_{j\imath}$ the Kronecker delta; $\operatorname{sym}^{2}$ and $\Lambda^{2}$ the symmetric and antisymmetric squares.

## The Load-Bearing Ideas

### 1. Three canonical forms on one space, and a Gram matrix is not a form

The Hermitian form $H(Q_1,Q_2)=Q_{1\blacktriangle}\overline{Q_{2\blacktriangle}}+Q_{1\blacktriangledown}\overline{Q_{2\blacktriangledown}}$ is linear, conjugate-linear, Hermitian, positive definite, with Gram matrix the identity; its real and imaginary parts are $g$ of inertia $(4,0)$ and, up to sign, the symplectic form of the realification, $H=g-i\Omega$. The bilinear form $B(Q_1,Q_2)=Q_{1\blacktriangle}Q_{2\blacktriangle}+Q_{1\blacktriangledown}Q_{2\blacktriangledown}$ is $\mathbb C$-bilinear, symmetric, nondegenerate, with Gram matrix also the identity, and its real part has inertia $(2,2)$, the form growing in two directions and decreasing in two; its isotropic cone is the union of the two complex lines $Q_\blacktriangle=\pm iQ_\blacktriangledown$. $\omega(Q_1,Q_2)=Q_{1\blacktriangle}Q_{2\blacktriangledown}-Q_{1\blacktriangledown}Q_{2\blacktriangle}$ is $\mathbb C$-bilinear, alternating, nondegenerate, and is the determinant of the matrix whose columns are $Q_1$ and $Q_2$. Two share a Gram matrix and are nevertheless different: the discriminator is $Q=(1,i)$, on the cone of $B$, where $H(Q,Q)=1+\lvert i\rvert^{2}=2$ and $B(Q,Q)=1+i^{2}=0$ — the rule being that for a sesquilinear form the reconstruction is $Q_1^{\mathsf T}G\overline{Q_2}$ and for a bilinear form $Q_1^{\mathsf T}GQ_2$, so the same $G$ with the bar in a different place gives opposite outcomes. The three are not proportional: proportional forms share their isotropic set, and $H$ has none while $B$ has a cone; $\omega$ and $\operatorname{Im}H$ are also not the same form, being separated by their symmetry groups, $g^{\mathsf T}\omega g=(\det g)\omega$.

### 2. The tensor square splits by the swap alone

The swap $\tau(Q_1\otimes Q_2)=Q_2\otimes Q_1$ is an involution, so $\mathbb C^{2}\otimes\mathbb C^{2}=\operatorname{sym}^{2}\mathbb C^{2}\oplus\Lambda^{2}\mathbb C^{2}\cong3\oplus1$, of complex dimensions three and one, proved from the swap alone with no form and no choice. The one-dimensional summand is the $\omega$-direction, since $\omega(Q_1,Q_2)$ is the coefficient of $e_1\wedge e_2$ in $Q_1\wedge Q_2$; read as spins it is the singlet and the symmetric summand the triplet; read as forms it is the determinant, because there is exactly one alternating form on $\mathbb C^{2}$ up to scale, so its tensor square is the only pairing antisymmetric in each factor separately.

### 3. Each form tensors, and each power answers one question

$H^{\otimes n}$ is a Hermitian form on $(\mathbb C^{2})^{\otimes n}$, positive definite with Gram matrix the identity, giving the inner product and the Born weights $\langle\Xi_{\mathrm{wfn}}\lvert\tilde A\lvert\Xi_{\mathrm{wfn}}\rangle=(H^{\otimes n})(\Xi_{\mathrm{wfn}},\tilde A\Xi_{\mathrm{wfn}})$ — the metric that makes the space a Hilbert space. $B^{\otimes n}$ is complex bilinear symmetric, and at $n=2$ its quadratic form is $B^{\otimes2}(\Xi_{\mathrm{wfn}},\Xi_{\mathrm{wfn}})=\sum_{i,j}c_{ij}^{2}$ because $B(e_i,e_j)=\delta_{ij}$; this is the biquaternion norm, hence the interval. $\omega^{\otimes n}$ is complex bilinear and alternating in each slot separately, and its quadratic form is where the entanglement lives: the antisymmetric pairing, hence the concurrence, the charge conjugation and the Bell basis. The space of invariant quadratic forms on $\mathbb C^{4}$ under the group preserving all three is two-dimensional, so no fourth form is needed and none is available.

### 4. The two-qubit identity

$\omega\otimes\omega(\Xi_{\mathrm{wfn}},\Xi_{\mathrm{wfn}})=\sum_{i,j,\imath,l}\omega_{ij}\omega_{\imath l}c_{i\imath}c_{jl}=2(c_{00}c_{11}-c_{01}c_{10})=2\det c$, because the only nonzero entries of $\omega$ are $\omega_{01}=1$ and $\omega_{10}=-1$ in each index family, and the four surviving terms give $c_{00}c_{11}-c_{01}c_{10}-c_{10}c_{01}+c_{11}c_{00}$. The factor of two is the two orderings: $\det c=\omega(r_0,r_1)$ applies $\omega$ to the two rows, while the tensor square applies it to both index families at once and counts both orderings separately; the modulus is unaffected, so $C=2\lvert\det c\rvert=\lvert\omega\otimes\omega(\Xi_{\mathrm{wfn}},\Xi_{\mathrm{wfn}})\rvert$ for a normalized state. The check: verified on two hundred random normalized states with zero failures, comparing $\omega\otimes\omega$ against $2\det c$ and the modulus against the Wootters concurrence; on the four Bell states the value is $\pm2$ in modulus before normalisation, that is $\pm1$ for the normalized states. In the Bell basis the symmetric matrix of $\omega\otimes\omega$ has eigenvalues $\pm1$ with multiplicity two each, so the form has inertia $(2,2)$. The two-qubit module therefore carries two independent quadratic forms of the same degree — the norm $B^{\otimes2}$ of inertia $(4,0)$ and the concurrence form of inertia $(2,2)$ — and the second is the one that measures entanglement. Not claimed: the identity introduces no third object, only equates two numbers the corpus already had; and the equivalences of the forms are level-dependent — on $\mathbb R^{4}$ all three alternating forms are equivalent, on $\mathbb C^{2}$ they are not proportional, and the algebra's own alternating forms live on real dimension eight and are preserved by the $*$-unitary groups, so rank and field separate them.

## Five-Sentence Summary

1. On $\mathbb C^{2}$ there are three canonical forms — the Hermitian $H$, the bilinear $B$ and the alternating $\omega$ — and the first two share a Gram matrix without being the same form.
2. The swap splits the tensor square into symmetric and antisymmetric parts, $3\oplus1$, with no form needed.
3. Each form tensors: $H^{\otimes n}$ gives the Born weights, $B^{\otimes n}$ the norm and interval, $\omega^{\otimes n}$ the entanglement measures.
4. The tensor square of $\omega$ on a two-qubit state equals $2\det c$, whose modulus is the concurrence, verified on two hundred random states.
5. The concurrence form has inertia $(2,2)$ against the norm's $(4,0)$, and no fourth form exists.

## One-Sentence Version

The concurrence is the modulus of the second tensor power of the one-qubit alternating form applied to the state, which is $2\lvert\det c\rvert$, and this is the third of exactly three canonical forms each tensoring to answer one question about $n$ qubits.

## What This Simplification Omits

- The introduction's bridge framing; the section on which group preserves which form; the parity boundary; charge conjugation as the same pairing; the bilinearity criterion; the Peirce route and the conjugation trap; the notation table and further reading.

Kept: the claim; the symbol list; the three forms with the discriminator and the non-proportionality; the swap splitting; the three tensor powers with their table of uses; the two-qubit identity with the factor of two, the numerical check and the inertias; and the not-claimed scope.
