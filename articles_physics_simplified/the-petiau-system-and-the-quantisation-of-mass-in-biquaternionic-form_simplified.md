# __The Petiau System and the Quantisation of Mass in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-petiau-system-and-the-quantisation-of-mass-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Lanczos feedback makes the mass a number, the Einstein–Mayer promotion makes it a biquaternion operator acting from the right whose eigenvalues are the doublet's two mass-squareds, Petiau's third equation makes that mass field a dynamical field and so closes the system at the price of linearity — and the resulting quartic Hamiltonian $H=C_0\mu^{4}k^{2}$ is compared with Barut's leptonic formula, which is an empirical fit the algebra does not derive.

**Symbols:** $\tilde Q_1,\tilde Q_2$ the Lanczos spin-$\frac{1}{2}$ fields, $\tilde Q_3$ the Einstein–Mayer spin-0 field; $\tilde\nabla_\Phi$ the gradient, $\Box_\Phi$ the d'Alembertian; $m=2\pi\nu_m$ the mass in inverse-length units, $\tilde m_{\mathrm{fld}}$ the mass biquaternion, $\natural$ the quaternion norm/conjugate pairing, $\tilde Q_{\mathrm{id}}$ a Hermitian idempotent; $G$ a $*$-unitary biquaternion; $k$ the elliptic modulus, $\mu$ the proper mass, $C_0$ a constant; $H$ the Hamiltonian; $M(N)$ Barut's mass, $M_e$ the electron mass, $2\pi\alpha_u$ the fine-structure constant, $N=0,1,2,\dots$ the lepton-chain quantum number, $M_u$ the up-quark mass.

## The Load-Bearing Ideas

### 1. From Maxwell to a mass that is an operator

Maxwell's source-free equation is $\tilde\nabla_\Phi\tilde F=0$; Lanczos's system replaces the source by the other field, $\tilde\nabla_\Phi\tilde Q_1=m\tilde Q_2$, $\tilde\nabla_\Phi\tilde Q_2=m\tilde Q_1$, and composing the two gives $\Box_\Phi\tilde Q_1=m^{2}\tilde Q_1$, $\Box_\Phi\tilde Q_2=m^{2}\tilde Q_2$, with $m$ a number the same for both fields. Einstein and Mayer (1933) promoted that scalar to a biquaternion $\tilde m_{\mathrm{fld}}$, giving $\tilde\nabla_\Phi\tilde Q_1=\tilde Q_2\tilde m_{\mathrm{fld}}^{*}$ and $\tilde\nabla_\Phi\tilde Q_2=\tilde Q_1\tilde m_{\mathrm{fld}}$; a constant central $\tilde m_{\mathrm{fld}}=me_t$ reduces to Lanczos because a central element commutes with everything, and that reduction is not the point. The point is the eigenvalue: $\Box_\Phi\tilde Q_1=\tilde Q_1(\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*})$ and $\Box_\Phi\tilde Q_2=\tilde Q_2(\tilde m_{\mathrm{fld}}^{*}\tilde m_{\mathrm{fld}})$, so the mass is no longer a number multiplying the field but an operator acting on the field from the right, and the mass-squareds of the two fields are its eigenvalues. The content in one sentence: the mass of a spin-$\frac{1}{2}$ doublet is not a number but a biquaternion, and the two masses of the doublet are its two eigenvalues.

| mass field $\tilde m_{\mathrm{fld}}$ | $\tilde m_{\mathrm{fld}}\tilde m_{\mathrm{fld}}^{*}$ | mass-squareds | reading |
| --- | --- | --- | --- |
| real scalar $se_t$ | $s^{2}e_t$ | $s^{2}$, $s^{2}$ | degenerate doublet |
| Hermitian idempotent $\tilde Q_{\mathrm{id}}$ | $\tilde Q_{\mathrm{id}}$ | $1$, $0$ | split doublet |
| singular, $\langle\tilde m_{\mathrm{fld}}\rangle_\natural=0$ | rank-deficient | $\eta$, $0$ | one massless mode |
| general | Hermitian, positive | $m_1^{2}$, $m_2^{2}$ | a massive doublet |

### 2. Petiau closes the system, and it costs linearity

Einstein–Mayer's mass field is put in by hand; Petiau's 1965 step is to give it an equation of its own in the same feedback spirit: $\tilde\nabla_\Phi\tilde Q_1=\tilde Q_2\tilde Q_3$, $\tilde\nabla_\Phi\tilde Q_2=\tilde Q_1\tilde Q_3$, $\tilde\nabla_\Phi\tilde Q_3=\tilde Q_1\tilde Q_2$, with $\tilde Q_3$ a spin-0 field. The system is closed in Petiau's sense: every field on the right of some equation is differentiated on the left of another. It reduces exactly to Lanczos when the spin-0 field is a constant, $\tilde Q_3=me_t$, because a central scalar commutes with a biquaternion, and this reduction is checked element by element on random fields. The price is linearity: in a linear theory superpositions of solutions are solutions, and the closed system has no such structure.

### 3. Double-periodic waves and the quantised amplitude

The free solutions of the linear wave equation are single-periodic, $\sin(kz)$ and $\cos(kz)$, with one period; Petiau's closed system has double-periodic solutions, and a linear wave has one scale, its frequency, with a free amplitude, while a Petiau wave has two independent periods and a fixed amplitude. The elliptic modulus $k$ carries the interpolation: at $k=0$ the elliptic functions degenerate to the trigonometric ones and the wave is a pure de Broglie wave, at $k=1$ the other degeneracy gives the soliton. The closure constrains the constants a linear equation leaves free, and two are singled out: the amplitude of the wave and the proper mass $\mu$ in the argument — both are quantised. That quantisation is recorded as Petiau's result and not re-derived, because it comes from the periodic-orbit structure of the nonlinear system.

### 4. The Hamiltonian is quartic in the proper mass

Constructing the Hamiltonian of the closed system from its first integrals gives $H=C_0\mu^{4}k^{2}$, quartic in the proper mass and quadratic in the modulus. For a single particle the total energy of the field is its effective mass, so the relation says the effective mass scales as the fourth power of the proper mass.

### 5. The empirical comparison, and its exact status

Barut's leptonic formula (1979) is $M(N)=M_e(1+\frac32\alpha_u^{-1}\sum_{n=0}^{N}n^{4})$, with the increment from one lepton to the next growing as $N^{4}$: it gives $1.6697\times10^{-23}$ for the electron against $9.109\times10^{-31}$ measured, $1.882\times10^{-28}$ against $1.884\times10^{-28}$ for the muon, and $3.184\times10^{-27}$ against $3.180\times10^{-27}$ for the tau, agreement at a few parts in $10^{3}$ for a one-parameter formula, and it predicts a fourth charged lepton at about $3.3654\times10^{-19}$ and a fifth near $1.209\times10^{-18}$. The fourth is excluded by the $Z$ width, and any reading of the formula as a framework prediction has to explain its absence, which the source does not. The quark extension takes a different lightest mass, $M_u=M_e/7.47$, and the source's attempt to explain the number rather than fit it is $M_e/M_u=[\sin(\pi/4)/\sin(\pi/12)]^{2}=7.464$, the two exceptional moduli of the elliptic functions being the harmonic and equianharmonic cases. The three parts have three statuses: the formula is an external empirical fit, the fourth-power contact between $H=C_0\mu^{4}k^{2}$ and the $n^{4}$ increment is a numerical resemblance, and the moduli ratio $7.464$ is exact arithmetic while the assignment of the harmonic case to leptons and the equianharmonic case to quarks is a choice. None of the three derives a mass from the algebra: the input masses $M_e$ and $M_u$ are measured, and the framework supplies the $n^{4}$ shape only by analogy with a quartic Hamiltonian.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the coordinates in which the article's objects are printed.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. Lanczos's feedback gives a massive wave equation with a numerical mass, and Einstein–Mayer's promoted biquaternion mass makes the mass an operator from the right whose two eigenvalues are the doublet's mass-squareds.
2. The eigenvalues give a degenerate doublet for a real scalar, a split doublet for a Hermitian idempotent, and one massless mode for a singular mass field.
3. Petiau's third equation closes the system, reduces to Lanczos for a constant spin-0 field, and destroys the superposition principle.
4. The closed system has double-periodic waves with quantised amplitude and proper mass, and its Hamiltonian is $H=C_0\mu^{4}k^{2}$, quartic in the proper mass.
5. Barut's formula fits the lepton masses to a few parts in $10^{3}$ and predicts a fourth charged lepton near $3.3654\times10^{-19}$ that the $Z$ width excludes, and neither the formula nor the $7.464$ moduli ratio derives a mass from the algebra.

## One-Sentence Version

The mass becomes an operator whose eigenvalues are a doublet's two mass-squareds, Petiau's closure makes that operator dynamical at the cost of linearity and yields a quartic Hamiltonian, and the comparison with Barut's empirical formula is a resemblance and a fit, not a derivation.

## What This Simplification Omits

- The companion-article references, the superposition identity for the Lanczos system, the detailed elliptic-function account, the open questions and the notation table.

Kept: the claim; the symbol list; the Lanczos-to-Einstein–Mayer chain with the eigenvalue equations and their one-sentence content; the eigenvalue table; the Petiau closure with its reduction and cost; the double-periodic waves with the modulus and quantised amplitude; the quartic Hamiltonian; and the Barut numbers, the $Z$-width exclusion, the $7.464$ ratio and the three statuses.
