# __Spin-1 Condensates and the Spinor Order Parameter in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/spin-1-condensates-and-the-spinor-order-parameter-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spin-one condensate's three-component order parameter is exactly a vector in the symmetric square of the fundamental module, so the ferromagnetic state is the symmetrised product of two identical fundamental idempotents and the polar state that of two antipodal ones, and the uniform mean-field energy depends on the state only through the two quadratic invariants $\lvert\langle\vec F\rangle\rvert^{2}$ and $\langle F_z^{2}\rangle$ — the algebra determines the form of the functional, not its coefficients.

**Symbols:** $\tilde\Xi(\vec r)=\Xi_{\mathrm{wfn}}(\vec r)e^{i\theta_{\mathrm{pha}}(\vec r)}\vec\varkappa_{\mathrm{ord}}(\vec r)$ the condensate wave function with $\lvert\Xi_{\mathrm{wfn}}\rvert^{2}=n$ the density and $\vec\varkappa_{\mathrm{ord}}=(\varkappa_+,\varkappa_0,\varkappa_-)$ the unit spinor; $F_x,F_y,F_z$ the spin-one matrices in units where $F_z$ has eigenvalues $+1,0,-1$ and $\vec F^{2}=2I_3$; $\langle\vec F\rangle=\vec\varkappa_{\mathrm{ord}}^{\dagger}\vec F\vec\varkappa_{\mathrm{ord}}$ the magnetic order parameter; $\theta_{\mathrm{rat}}$ a rotation angle and $\vec u\in S^{2}$ a direction; $G=\mathrm U(1)_{\mathrm{phase}}\times\mathrm{SU}(2)_{\mathrm{spin}}$ the symmetry; $\nu_m=\frac{mc}{h}$ the mass wave number; $c_0,c_2$ contact couplings from scattering lengths $a_0,a_2$; $p\propto B$, $q\propto B^{2}$ the linear and quadratic Zeeman terms; $\mathcal Q_{ij}=\langle F_iF_j\rangle-\frac23\delta_{ij}$ the nematic tensor; $\tilde\Pi_{\mathrm{id,sym}}=\frac14(3e_t\otimes e_t-\sum_\imath\vec e_\imath\otimes\vec e_\imath)$; $n_3,n_8$ Bloch coordinates.

## The Load-Bearing Ideas

### 1. The mean-field setting and the symmetry

The condensate is a macroscopic wave function with three internal components, $\tilde\Xi=\Xi_{\mathrm{wfn}}e^{i\theta_{\mathrm{pha}}}\vec\varkappa_{\mathrm{ord}}$ with $\lvert\Xi_{\mathrm{wfn}}\rvert^{2}=n$ (the amplitude named through its square, because the root of a density is a half power of the base units) and $\vec\varkappa_{\mathrm{ord}}^{\dagger}\vec\varkappa_{\mathrm{ord}}=1$; the spin matrices satisfy $[F_i,F_j]=i\epsilon_{ij\ell}F_\ell$ and $\vec F^{2}=2I_3$, and $\langle\vec F\rangle$ is a real three-vector with $\lvert\langle\vec F\rangle\rvert\le1$. The atomic Hamiltonian is invariant under $\vec\varkappa_{\mathrm{ord}}\mapsto e^{i\theta_{\mathrm{pha}}}e^{-i\theta_{\mathrm{rat}}\vec u\cdot\vec F}\vec\varkappa_{\mathrm{ord}}$, that is under $G=\mathrm U(1)_{\mathrm{phase}}\times\mathrm{SU}(2)_{\mathrm{spin}}$, the factors commuting because one is a phase on all three components and the other rotates them among themselves. The mean-field energy density is $\mathcal E=\frac{hc}{8\pi^{2}\nu_m}\lvert\vec\nabla_\Phi\tilde\Xi\rvert^{2}+Vn+\frac{c_0}{2}n^{2}+\frac{c_2}{2}n^{2}\lvert\langle\vec F\rangle\rvert^{2}+p\langle F_z\rangle+q\langle F_z^{2}\rangle$, with $c_0=\frac{4\pi h^{2}}{12\pi^{2}m}(2a_2+a_0)$ and $c_2=\frac{4\pi h^{2}}{12\pi^{2}m}(a_2-a_0)$.

### 2. Only one invariant carries the spinor's direction

The fourth term is the only place the direction of the spinor enters the interaction energy, and it depends on the spinor only through the single invariant $\lvert\langle\vec F\rangle\rvert^{2}$; a spinor minimising at fixed density therefore extremises the magnetic order, at $\lvert\langle\vec F\rangle\rvert=1$ with $\vec\varkappa_{\mathrm{ord}}\propto e^{-i\theta_{\mathrm{rat}}\vec u\cdot\vec F}(1,0,0)^{T}$ (rotations of the stretched state, the spin-one coherent states, each with $\langle\vec F\rangle=\vec u$), and at $\lvert\langle\vec F\rangle\rvert=0$ with $\vec\varkappa_{\mathrm{ord}}\propto e^{-i\theta_{\mathrm{rat}}\vec u\cdot\vec F}(0,1,0)^{T}$ (rotations of $m=0$). Two invariants therefore suffice for the uniform ground state: $\lvert\langle\vec F\rangle\rvert^{2}$, the magnetic order, and $\langle F_z^{2}\rangle$, the alignment with the field.

### 3. The spinor is a vector in the symmetric sector

With the coupled basis $\lvert1,+1\rangle=\lvert\uparrow\uparrow\rangle$, $\lvert1,0\rangle=\frac{1}{\sqrt2}(\lvert\uparrow\downarrow\rangle+\lvert\downarrow\uparrow\rangle)$, $\lvert1,-1\rangle=\lvert\downarrow\downarrow\rangle$, a symmetric two-fundamental amplitude $(c_{\uparrow\uparrow},c_{\uparrow\downarrow},c_{\downarrow\uparrow},c_{\downarrow\downarrow})$ with $c_{\uparrow\downarrow}=c_{\downarrow\uparrow}$ corresponds to $\vec\varkappa_{\mathrm{ord}}=(c_{\uparrow\uparrow},\sqrt2c_{\uparrow\downarrow},c_{\downarrow\downarrow})$, exactly. In the framework the triplet sector is the image of $\tilde\Pi_{\mathrm{id,sym}}$ on $V\otimes V$ of $\mathbb B\otimes_{\mathbb C}\mathbb B\cong M_4(\mathbb C)$, the spin-one operators are $\tilde F_\imath=\tilde S_{\Psi,k}^{(1)}+\tilde S_{\Psi,k}^{(2)}$ acting irreducibly on the triplet and annihilating the singlet, and a condensate state is $\rho=\tilde\Pi_{\mathrm{id,sym}}\rho\tilde\Pi_{\mathrm{id,sym}}$ with $\rho\ge0$, $\operatorname{Tr}\rho=1$; the spinor is its pure representative $\rho=\lvert\vec\varkappa_{\mathrm{ord}}\rangle\langle\vec\varkappa_{\mathrm{ord}}\rvert$. Counting parameters confirms it: a unit spinor has five real parameters, the global phase is unobservable leaving four, the dimension of $\mathbb{CP}^{2}$.

### 4. The two order parameters are the first and second moments

The magnetic order is the linear expectation $\langle F_\imath\rangle=\operatorname{Tr}(\rho\tilde F_\imath)$ and the alignment the quadratic one $\langle F_z^{2}\rangle=\operatorname{Tr}(\rho\tilde F_z^{2})=\frac23+\frac{n_3}{\sqrt3}-\frac{n_8}{3}$, verified on random pure states; the quadratic operators have one further independent expectation, the traceless symmetric nematic tensor $\mathcal Q_{ij}=\langle F_iF_j\rangle-\frac23\delta_{ij}$ with $\operatorname{Tr}\mathcal Q=0$. For the polar state aligned with director $\vec u$, $\mathcal Q_{ij}=\frac13\delta_{ij}-\vec u_i\vec u_j$, invariant under $\vec u\to-\vec u$ — which is why the polar order parameter is a director and not a vector.

### 5. Ferromagnetic and polar states as algebraic choices

Symmetrising two identical fundamental idempotents gives the spin-one coherent state, $\tilde\Pi_{\mathrm{id,sym}}(\tilde\Pi_{\mathrm{id}}(\vec u)\otimes\tilde\Pi_{\mathrm{id}}(\vec u))\tilde\Pi_{\mathrm{id,sym}}=\lvert\vec\varkappa_{\mathrm{ord},\vec u}\rangle\langle\vec\varkappa_{\mathrm{ord},\vec u}\rvert$, with $\lvert\langle\vec F\rangle\rvert=1$ verified on rotated states: the ferromagnetic order parameter is the axis of one fundamental idempotent, doubled. Symmetrising two antipodal idempotents gives the polar state, $\tilde\Pi_{\mathrm{id,sym}}(\tilde\Pi_{\mathrm{id}}(\vec u)\otimes\tilde\Pi_{\mathrm{id}}(-\vec u))\tilde\Pi_{\mathrm{id,sym}}=\frac12\lvert\vec\varkappa_{\mathrm{ord},\vec u,\mathrm{pol}}\rangle\langle\vec\varkappa_{\mathrm{ord},\vec u,\mathrm{pol}}\rvert$, verified directly — for $\vec u=\vec u_z$ the left side is $\frac12\lvert1,0\rangle\langle1,0\rvert$. The two families exhaust the extremes of the magnetic invariant and differ by one algebraic choice: whether the two symmetrised idempotents are the same or orthogonal. Their manifolds are $M_{\mathrm{FM}}=G/\mathrm U(1)_{\mathrm{diag}}\cong S^{2}\times S^{1}$ and $M_{\mathrm{polar}}=G/(\mathrm U(1)\rtimes\mathbb Z_2)\cong(S^{2}/\mathbb Z_2)\times S^{1}$, three real dimensions each, the second with an unoriented director; these topologies govern the defects.

### 6. The energy in Bloch coordinates, and the phase diagram

The uniform energy is $\mathcal E_{\mathrm{uniform}}=\frac{c_0}{2}n^{2}+\frac{c_2}{2}n^{2}\lvert\vec s(n)\rvert^{2}+q(\frac23+\frac{n_3}{\sqrt3}-\frac{n_8}{3})+p\,s_3(n)$ with $s_1=\sqrt{\frac23}(n_1+n_6)$, $s_2=\sqrt{\frac23}(n_2+n_7)$, $s_3=\frac{1}{\sqrt3}n_3+n_8$, so the ground-state problem is the minimisation of a quadratic function of the Bloch vector over the spin-one state space, the competition of two quadratic forms; a numerical minimisation over all spin-one states gives:

| $c_2n$ | $q$ | Ground state | $\lvert\langle\vec F\rangle\rvert$ | $\langle F_z^{2}\rangle$ |
| --- | --- | --- | --- | --- |
| $<0$ | $0$ | ferromagnetic | $1$ | $1$ |
| $>0$ | $>0$ | polar | $0$ | $0$ |
| $>0$ | $<0$ | broken axisymmetric | $0$ | $1$ |
| $<0$ | $>0$ | tilted, partially magnetised | $<1$ | intermediate |

The three named phases sit at the corners of the $(c_2,q)$ plane; the fourth row is the region where the quadratic Zeeman term reduces the magnetic order without destroying it. Not claimed: the framework determines the form of the functional, not its coefficients — the couplings $c_0,c_2,p,q$ are imported from scattering and field strengths — and the standard mean-field theory is recapitulated, not replaced.

## Five-Sentence Summary

1. A spin-one condensate is a three-component order parameter with density $n$, phase and unit spinor, symmetric under $\mathrm U(1)_{\mathrm{phase}}\times\mathrm{SU}(2)_{\mathrm{spin}}$.
2. The interaction energy sees the spinor only through $\lvert\langle\vec F\rangle\rvert^{2}$, so two quadratic invariants, magnetic order and alignment $\langle F_z^{2}\rangle$, fix the uniform ground state.
3. The spinor is exactly a vector in $\operatorname{sym}^{2}V$, the triplet sector of two fundamental factors, with four real parameters after the phase.
4. Ferromagnetic and polar states are the symmetrised products of identical and antipodal fundamental idempotents, with manifolds $S^{2}\times S^{1}$ and $(S^{2}/\mathbb Z_2)\times S^{1}$.
5. The energy is a quadratic function of the Bloch vector whose minimisation reproduces the ferromagnetic, polar, broken-axisymmetric and tilted phases, with the coefficients imported.

## One-Sentence Version

The spin-one condensate's order parameter is a vector in the symmetric square of the fundamental module, its phases are distinguished by whether the symmetrised idempotents are identical or antipodal, and its uniform energy is a competition of the two quadratic invariants the algebra supplies.

## What This Simplification Omits

- The introduction's motivation; the derivation of the mean-field energy from scattering theory; the detailed parameter counting in the symmetric sector; the what-is-imported table; the notation table and further reading.

Kept: the claim; the symbol list; the mean-field setting and symmetry; the single-invariant argument; the symmetric-sector identification; the two order parameters; the ferromagnetic/polar constructions with manifolds; and the Bloch-coordinate energy with the phase table.
