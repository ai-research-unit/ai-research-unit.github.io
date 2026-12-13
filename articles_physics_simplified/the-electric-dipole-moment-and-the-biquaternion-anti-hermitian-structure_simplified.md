# __The Electric Dipole Moment and the Biquaternion Anti-Hermitian Structure (simplified)__

----> <a href="../articles_physics/the-electric-dipole-moment-and-the-biquaternion-anti-hermitian-structure.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The electric dipole moment's insertion multiplies the field by $-\vec e_{\imath}$, an anti-Hermitian element, so the EDM belongs to the material sector $\mathbb{B}_{\Phi}$ while the magnetic-moment insertion multiplies by the Hermitian $i\vec e_{\imath}$ and belongs to the informational sector $\mathbb{B}_{\Psi}$ — and the two are one Hodge duality and one factor of $i$ apart, which is why a Hermitian Lagrangian needs the explicit $i$ and why the EDM is the CP-odd member of the pair.

**Symbols:** $\tilde{\Xi}$ the field of the biquaternion algebra $\mathbb{B}$; $d$ the EDM; $\mu$ the magnetic moment; $\vec e_{\imath}$ the spatial units; $i\vec e_{\imath}$ twice the spin, $\tilde{S}_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$; $F_{\imath\jmath}$ the field strength with $F_{0i}=E_i$ and $F_{ij}=-\epsilon_{\imath\jmath\ell}B_{\imath}$; $\mathcal{G}$ a bivector insertion and $\mathcal{O}$ a bivector composed with the chirality basis operator; $\mathcal{D}$ the Hodge dual on insertions; $\mathcal{C}$ the chirality basis operator, right multiplication by $-i\vec e_z$; $\Lambda$ the new-physics scale; $\theta_{\mathrm{pha}}$ the CP-odd phase; $F_1,F_2,F_3$ the charge, magnetic and EDM form factors.

## The Load-Bearing Ideas

### 1. The operator, its dimension and its size

The covariant interaction is $\mathcal{L}_{\mathrm{EDM}}=id\sum_{\imath} E_{\imath}\tilde{\Xi}^*i(\vec e_{\imath}\tilde{\Xi})\vec e_x+id\sum_{\imath} B_{\imath}\tilde{\Xi}^*i(\vec e_{\imath}\tilde{\Xi}\vec e_z)\vec e_x$, and its nonrelativistic limit is $H_{\mathrm{NR}}=-d\sum_{\imath} E_{\imath} i\vec e_{\imath}$, left multiplication by an element of $\mathbb{B}_{\Psi}$. The explicit $i$ is required for a Hermitian Lagrangian, and it is where the article's central point first appears: the insertion multiplies by $-\vec e_{\imath}$, which is anti-Hermitian, while the $i$ of the coupling is anti-Hermitian too, so the two make the product Hermitian for real $d$.

The dimension: $d$ is a charge times a length, and every bound is quoted as the ratio $d/e$, a length in Planck lengths. The standard estimate for a fermion of mass $m_f$ is $d\sim e\frac{m_f}{\Lambda^2}\frac{1}{2\pi}\sin\theta_{\mathrm{pha}}$: the smaller the bound, the larger the scale probed, and the heavier the fermion, the larger the contribution.

### 2. The Hermiticity is the class of an element

An insertion acts as $Q\mapsto aQb$, with $b=e_t$ when it carries no right factor, and its adjoint is $Q\mapsto a^*Qb^*$, because the star reverses the order and the trace defining the pairing is cyclic, so $b^*$ moves back to the right. The insertion is Hermitian exactly when the two factors are both fixed by the star or both reversed by it.

The spatial unit is anti-Hermitian, $\vec e_{\imath}^*=-\vec e_{\imath}$, and the central imaginary is anti-Hermitian, $i^*=-i$; so $i\vec e_{\imath}$ is Hermitian and $-\vec e_{\imath}$ anti-Hermitian. The four insertions fall out:

| insertion | action | left factor | right factor | class | sector |
|---|---|---|---|---|---|
| magnetic moment | $Q\mapsto i\vec e_{\imath} Q$ | $i\vec e_{\imath}$, Hermitian | $e_t$, Hermitian | Hermitian | $\mathbb{B}_{\Psi}$ |
| pseudotensor | $Q\mapsto\vec e_{\imath} Q\vec e_z$ | $\vec e_{\imath}$, anti-Hermitian | $\vec e_z$, anti-Hermitian | Hermitian | $\mathbb{B}_{\Psi}$ |
| EDM | $Q\mapsto-\vec e_{\imath} Q$ | $-\vec e_{\imath}$, anti-Hermitian | $e_t$, Hermitian | anti-Hermitian | $\mathbb{B}_{\Phi}$ |
| bare electric | $Q\mapsto i\vec e_{\imath} Q\vec e_z$ | $i\vec e_{\imath}$, Hermitian | $\vec e_z$, anti-Hermitian | anti-Hermitian | $\mathbb{B}_{\Phi}$ |

### 3. The Hodge dual, and why its square is minus one

The six bivectors are insertions of the same shape, $\mathcal{G}_{0k}:Q\mapsto i\vec e_{\imath} Q\vec e_z$ and $\mathcal{G}_{ij}:Q\mapsto i\vec e_{\imath} Q$, with $k$ the third spatial unit complementary to the pair. The dual exchanges the members of a pair and carries the sign of the central $-i$: $\mathcal{D}(\mathcal{G}_{0k})=+\mathcal{G}_{k\imath}$, $\mathcal{D}(\mathcal{G}_{k\imath})=-\mathcal{G}_{0k}$, and the same two lines for $\mathcal{O}$. Hence $\mathcal{D}^2=-1$, because the chirality basis operator is an involution and $(-i)(-i)=-1$ — the familiar Lorentzian sign of the Hodge star on two-forms, here a consequence of the basis operator's square.

The second writing is $\mathcal{D}(\mathcal{G}_{\imath\jmath})=\frac12\sum_{\rho\sigma}\epsilon_{\imath\jmath\rho\sigma}\varepsilon_\rho\varepsilon_\sigma\mathcal{G}_{\rho\sigma}$, checked against the composition on all twelve ordered pairs; the weights are what make the two writings agree. Dropping them gives the plain contraction, which takes the bare electric bivector to $+\mathcal{G}_{k\imath}$ and the rotation to $+\mathcal{G}_{0k}$ — agreeing on the first family, differing by a sign on the rotations, and squaring to $+1$ instead of $-1$, so the plain contraction is not the duality.

### 4. The collapse to minus a spatial unit, and the identity across sectors

Composing a bivector with the chirality basis operator on the timelike pair collapses: $\mathcal{O}_{0k}(Q)=i\vec e_{\imath}(-iQ\vec e_z)\vec e_z=i(-i)\vec e_{\imath} Q(\vec e_z\vec e_z)=-\vec e_{\imath} Q$ — the two factors of $\vec e_z$ and the two factors of $i$ are spent, and one spatial unit survives on the left; on the spatial pair the right factor stands, $\mathcal{O}_{ij}:Q\mapsto\vec e_{\imath} Q\vec e_z$.

No dictionary is needed, because the placement is an identity and not a map: $\mathcal{O}_{0k}=i\mathcal{D}(\mathcal{G}_{0k})=i\mathcal{G}_{k\imath}$ and $-\vec e_{\imath}=i(i\vec e_{\imath})$. The scalar $i$ and the element $i\vec e_{\imath}$ are different objects — $i$ central and anti-Hermitian, $i\vec e_{\imath}$ non-central and Hermitian — and their product is what carries one sector into the other.

The central structural statement: the EDM insertion is the anti-Hermitian material-sector insertion, and its Hermitian partner is the magnetic-moment insertion, one duality passage and one factor of $i$ away. The bare electric bivector is anti-Hermitian, and the dual alone does not preserve the class; the factor $i$ restores it.

### 5. The nonrelativistic reduction, and the factor of two

The identity $\mathcal{O}_{0k}=i(Q\mapsto i\vec e_{\imath} Q)$, with $(i\vec e_{\imath})^*=i\vec e_{\imath}$, $(i\vec e_{\imath})^2=e_t$, zero trace, $\{i\vec e_i,i\vec e_j\}=2\delta_{ij}e_t$ and $[i\vec e_i,i\vec e_j]=2i\epsilon_{\imath\jmath\ell}(i\vec e_{\imath})$, shows both facts at once: the EDM insertion is $i$ times a Hermitian, scalar-free, square-one element, and the three such elements close on the commutator as a spin.

The contraction counts the electric pair twice, as $(0,k)$ and $(k,0)$, and the two contributions are equal because the bivector and $F$ change sign together, so the factor of two is accounted. Then $\mathcal{L}_{\mathrm{EDM}}\supset-idE_{\imath}\tilde{\Xi}^*i(\mathcal{O}_{0k}\tilde{\Xi})\vec e_x=-idE_{\imath}\tilde{\Xi}^*i(-\vec e_{\imath}\tilde{\Xi})\vec e_x$, and since $-\vec e_{\imath}=i(i\vec e_{\imath})$ and $(-i)(i)=+1$, the same term reads $+dE_{\imath}\tilde{\Xi}^*i((i\vec e_{\imath})\tilde{\Xi})\vec e_x$; for a positive-energy field normalized to one the bilinear is the spin density with values $\pm1$, giving $\mathcal{L}_{\mathrm{EDM}}\to d\sum_{\imath} E_{\imath}\langle i\vec e_{\imath}\rangle$ and the stated $H_{\mathrm{NR}}$. The spin $i\vec e_{\imath}$ is Hermitian and informational; the EDM insertion is $i$ times it — the material-sector insertion is the central imaginary times the informational-sector spin.

### 6. Discrete symmetries, form factors, and the bounds

The EDM term is $\mathbf{P}$-odd, $\mathbf{T}$-odd and $\mathbf{CP}$-odd, with $\mathbf{C}$ even: under parity $\vec E\to-\vec E$ while the spin, a pseudovector, is unchanged. The EDM is the pseudotensor bilinear — the tensor times the chirality basis operator — and that table is the parity bookkeeping of the duality: the chirality operator flips the parity and the CP character, and the accompanying $i$ keeps the Hermiticity. There are two operators and not four, because the tensor and pseudotensor are duals.

The vertex $\Gamma_{\imath}\tilde{\Xi}=ie_{\imath}\tilde{\Xi}\vec e_{\mathrm{spt}(\imath)}F_1+\frac{i}{2m}2\pi\nu_{\Phi\jmath}\mathcal{G}_{\imath\jmath}\tilde{\Xi}F_2+\frac{i}{2m}2\pi\nu_{\Phi\jmath}\mathcal{O}_{\imath\jmath}\tilde{\Xi}F_3+\cdots$ reduces to $H_{\mathrm{NR}}=-\mu\sum_{\imath} B_{\imath} i\vec e_{\imath}-d\sum_{\imath} E_{\imath} i\vec e_{\imath}$ with $\mu=\frac{e}{4\pi\nu_m}(1+F_2(0))$ and $d=\frac{e}{4\pi\nu_m}F_3(0)$: the two coefficients are the zero-momentum form factors, multiplied by the same dimensionful factor and distinguished by the chirality basis operator.

Where a nonzero EDM comes from: the CKM phase, whose contribution arises only at three loops; the $\theta$ term, with $d_n/e\sim\theta\times2.46\times10^{16}$ forcing $|\theta|\lesssim10^{-10}$; and new physics with any CP-odd phase. The Standard Model's own EDMs are far below the bounds — the electron's arises only at four loops and is unobservably small — and the framework inherits this, supplying the insertion but no phase.

The bounds:

| System | Bound on $d/e$ | Method |
|---|---|---|
| Electron | $\lesssim2.77\times10^{3}$ | polar molecule (ThO), Ramsey spectroscopy |
| Neutron | $\lesssim4.47\times10^{6}$ | stored ultracold neutrons, magnetic resonance |
| Proton (indirect) | $\lesssim2.46\times10^{9}$ | atomic EDM, storage-ring proposals |
| Mercury-199 atom | $\lesssim1.85\times10^{3}$ | atomic EDM |

The reach: using $\frac{d}{e}\sim\frac{m_f}{\Lambda^2}\frac{1}{2\pi}\sin\theta_{\mathrm{pha}}$, with $m_e=1.670\times10^{-23}$, the numbers recomputed give $\frac{m_e}{(3.268\times10^{-17})^{2}}\,\frac{1}{2\pi}=2.469\times10^{9}$ Planck lengths; a scale of $3.268\times10^{-17}$ with an order-one phase would give an electron EDM some six orders of magnitude above the bound, and reproducing the bound requires $\Lambda\gtrsim3.268\times10^{-14}$ for an order-one phase and no loop suppression — which is why the electron EDM is a leading constraint and a target of the next generation of experiments.

Not supplied: the coefficient $d$, since the framework has no CP-violating phase of its own, no mechanism to generate one, and no prediction for the electron, neutron or proton EDM; a nonzero EDM is the statement that a phase exists, not a value the algebra fixes.

## Five-Sentence Summary

1. The EDM insertion multiplies by $-\vec e_{\imath}$, anti-Hermitian, placing it in the material sector, while the magnetic insertion multiplies by $i\vec e_{\imath}$, Hermitian, placing it in the informational sector.
2. Hermiticity is the class of one element under the star: an insertion $Q\mapsto aQb$ is Hermitian when its two factors are both fixed or both reversed, and the four insertions sort into exactly that pattern.
3. The Hodge dual exchanges the members of a pair and carries the central $-i$, squaring to $-1$; on the timelike pair the composition with the chirality basis operator collapses to $-\vec e_{\imath} Q$, so $\mathcal{O}_{0k}=i\mathcal{G}_{k\imath}$ and $-\vec e_{\imath}=i(i\vec e_{\imath})$ are identities across sectors.
4. The nonrelativistic limit follows from that identity, $H_{\mathrm{NR}}=-d\sum E_{\imath} i\vec e_{\imath}$, and the form factors give $\mu=\frac{e}{4\pi\nu_m}(1+F_2(0))$ and $d=\frac{e}{4\pi\nu_m}F_3(0)$.
5. The EDM is $\mathbf{P}$-, $\mathbf{T}$- and $\mathbf{CP}$-odd, the bounds reach $\lesssim2.77\times10^{3}$ for the electron and probe scales $\Lambda\gtrsim3.268\times10^{-14}$, and the framework supplies the insertion but not the phase or the value.

## One-Sentence Version

The electric dipole moment is the anti-Hermitian, material-sector twin of the magnetic moment — insertion $-\vec e_{\imath}$ against $i\vec e_{\imath}$, one Hodge duality and one factor of $i$ apart — so its Hermiticity, its parity and CP character, and its nonrelativistic form all follow from the class of a single algebra element, while its magnitude stays an empirical input the framework does not supply.

## What This Simplification Omits

- The introduction's division into established, transcribed and gap items, the reading order, the frame-sign preamble, the observable discussion, the discussion of where a phase could sit, the muon magnetic moment comparison, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the covariant Lagrangian and $H_{\mathrm{NR}}$; the explicit $i$ argument; the dimension, the conversion factor and the estimate; the adjoint rule with the cyclic trace; the anti-Hermiticity of $\vec e_{\imath}$ and $i$; the full four-insertion table; the bivector insertions; the dual with its four signs and $\mathcal{D}^2=-1$; the weighted contraction and the plain-contraction contrast; the collapse computation and the cross-sector identity with the two objects distinguished; the sector-placement conclusion; the reduction identity with all five algebraic properties; the double-counting argument and the full chain to $H_{\mathrm{NR}}$; the spin-sector remark; the parity and CP characters; the vertex with $F_1,F_2,F_3$ and the two coefficients; the CKM, $\theta$ and new-physics origins; the Standard Model's smallness; the four-row bound table; the reach computation with $2.469\times10^{9}$ Planck lengths and $\Lambda\gtrsim3.268\times10^{-14}$; and the not-supplied statement about the phase and the value.
