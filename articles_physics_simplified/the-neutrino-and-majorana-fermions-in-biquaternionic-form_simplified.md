# __The Neutrino and Majorana Fermions in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-neutrino-and-majorana-fermions-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Three words name three fermions, and in this framework the difference between them is a difference between three conditions on one element $\tilde\Xi$ of $\mathbb{B}$: an arbitrary element is Dirac, an element of one value is Weyl, and an element fixed by one antilinear involution is Majorana — so no second carrier is needed, and the involution is the coefficient conjugation multiplied by the central $i$.

The programme's own limit, stated at once: the framework supplies the flat kinematics and imports the dynamics — the field, the values, the conjugations and the pairings are the algebra's, and the Dirac operator is written here because the algebra can write it, not because the algebra forces it.

## The Load-Bearing Ideas

### 1. Three conditions, one carrier

The field is an element $\tilde\Xi$ of $\mathbb{B}$, with four complex coefficients and eight real components; chirality is a value of one operator, $\xi=-iR_{\mathrm{axf},\vec e_z}$ with $\xi Q=-iQ\vec e_z$ and $\xi^2=1$, a pure right multiplier that returns $-1$ on one part and $+1$ on the other, so $\xi\tilde\Xi_L=-\tilde\Xi_L$ and $\xi\tilde\Xi_R=+\tilde\Xi_R$. Every element is one part of each value, $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$, each part of two complex dimensions, and only the zero element has one part absent. A product takes the value of its right factor, $(QR)\vec e_z=Q(R\vec e_z)$, and a left multiplication keeps the value.

| Notion | Condition on the element | Real components | Chiral parts |
|---|---|---|---|
| Dirac | none: an arbitrary element | $8$ | two, independent |
| Weyl | one value absent, $\tilde\Xi=\tilde\Xi_L$ or $\tilde\Xi=\tilde\Xi_R$ | $4$ | one |
| Majorana | fixed by a conjugate-linear involution, $\tilde\Xi=\tilde\Xi_c$ | $4$ | two, mutually conjugate |

The counts are read off the algebra: four complex coefficients give eight real ones; a single value gives four; and an antilinear involution of the eight-dimensional real space has a four-dimensional fixed space, because multiplication by $i$ exchanges its $+1$ and $-1$ eigenspaces and the two have equal dimension. An element is not a column and a value is not an ideal: a reader who writes the element as a column of four numbers is displaying it in the idempotent basis, a choice of frame the algebra does not make — the display is legitimate, and the article does not use it.

### 2. The charge conjugation

Three requirements fix it, each a requirement on the equation rather than on the name: it is conjugate-linear and involutive, $\mathcal{C}(\alpha\tilde\Xi)=\bar\alpha\,\mathcal{C}\tilde\Xi$ and $\mathcal{C}^2=1$ — a linear map would be a symmetry of the field rather than a map to the conjugate field, and a map of square $-1$ has no real fixed points at all; it exchanges the two values, since the conjugate of a left-handed field is right-handed; and it commutes with the kinetic operator, without which a field self-conjugate at one time would not stay so.

Why the pairing is writable at all: the compact factor is $\mathrm{SU}(2)=\mathrm{Spin}(3)$, and its module and the module conjugate to it are equivalent, $2\cong\bar2$, because the group has no independent conjugate spinor — so a bilinear pairing a field with its own conjugate is a scalar construction and not an accident.

The frame is four multipliers of the axis-free frame, $\digamma_{\mathrm{frm},0}:\tilde\Xi\mapsto\tilde\Xi\vec e_x$ and $\digamma_{\mathrm{frm},k}:\tilde\Xi\mapsto\vec e_k\tilde\Xi\vec e_y$ for $k=x,y,z$, all four real because the coefficient conjugation fixes the invertibles and negates only $i$; with $\digamma_{\mathrm{frm},0}^2=-1$, $\digamma_{\mathrm{frm},k}^2=+1$ and $\{\digamma_{\mathrm{frm},k},c_l\}=0$ for $k\neq l$, read at once from $\vec e_x^2=-1$ and $\vec e_k^2\vec e_y^2=(-1)(-1)=+1$. With $x_0=r'_t$, $Q_t=iq'_t$ and $Q_k=q_k$ the material reading of the coordinates, the operator is

$$
D=\sum_{\imath}\varepsilon_{\imath}c_{\imath}\frac{\partial}{\partial x_{\imath}},\qquad \varepsilon=(1,-1,-1,-1),\qquad D^2=\Box_\Phi=-\frac{\partial^2}{\partial {r'_t}^2}+\Delta_\Phi,
$$

the sign vector being the one that makes the square the d'Alembertian; the minus on the time term is the square of the $i$ in $Q_t=iq'_t$, since the derivative is taken with respect to an imaginary coefficient, and $i^2=-1$ is the whole of the sign. The operator carries no $i$; the $i$ of a plane wave comes from the wave.

The conjugation is

$$
\tilde\Xi_c=\mathcal{C}\tilde\Xi=i\,\bar{\tilde{\Xi}},
$$

the coefficient conjugate of the element times the central imaginary, and four one-line checks fix it, the first being $\mathcal{C}^2\tilde\Xi=i\,\overline{i\bar{\tilde\Xi}}=i(-i)\tilde\Xi=\tilde\Xi$.

### 3. The Majorana condition and the mass

The condition is $\tilde\Xi=\tilde\Xi_c=i\bar{\tilde\Xi}$, one antilinear equation on eight real parameters with four-dimensional solutions, and it ties the two values together: taking the $L$ and $R$ parts gives $\tilde\Xi_L=i\overline{\tilde\Xi_R}$ and $\tilde\Xi_R=i\overline{\tilde\Xi_L}$, so each value is determined by the conjugate of the other — that is the precise sense in which a Majorana field has two chiral parts and half the freedom of a Dirac field. The equation is

$$
D\,\tilde\Xi=2\pi\nu_m\,\tilde\Xi_c,
$$

with $m$ real and $\nu_m=m$ the mass wave number, the inverse mass length.

The constraint is propagated: applying $\mathcal{C}$ gives $D\,\mathcal{C}\tilde\Xi=\mathcal{C}(D\tilde\Xi)=2\pi\nu_m\tilde\Xi$, so the conjugate field solves the same equation with the two sides exchanged, and the deviation $\delta=\tilde\Xi-\mathcal{C}\tilde\Xi$ solves $D\delta=-m\delta$; the equation being first order in time, the deviation is fixed by its value at one time, so a field self-conjugate at one time stays self-conjugate always. The sign in front of $m$ is not a change of mass but the reversal of frequency the conjugation performs on the symbol, and the squared operator sees neither sign.

The mass shell is unchanged: squaring and using $\mathcal{C}^2=1$ and $D^2=\Box_\Phi$ gives $\Box_\Phi\tilde\Xi=4\pi^2\nu_m^2\tilde\Xi$, so a plane wave sits on $N=-m^2$ exactly as in the Dirac case — the restriction has removed half the degrees of freedom and nothing else. No single mode is self-conjugate: at fixed momentum the equation reads $D_pu=m\,\mathcal{C}u$ and $\mathcal{C}$ anticommutes with $D_p$, so it carries the kernel of $D_p-m$ to the kernel of $D_p+m$, and the self-conjugate field is a pair of opposite frequencies, one amplitude each.

### 4. Which bilinears survive

Two things decide the fate of a bilinear, and neither is a computation of a value: the parity of the bilinear under the conjugation, since the field is fixed by $\mathcal{C}$ and an image carrying a minus sign makes the bilinear its own negative; and the sign of the exchange, since the image is the bilinear with the two fields interchanged, which carries a minus sign for anticommuting components and none for commuting ones. The results: the scalar pairing built from $\digamma_{\mathrm{frm},0}$ is even and survives, so the mass term is permitted; the vector current built from $c_{\imath}$ is odd and vanishes for every index; the axial current built from $c_{\imath}$ and $\xi$ is even and survives.

The vanishing of the vector current is the statement that a self-conjugate field carries no fermion number; the two surviving bilinears are what such a field can couple to — the scalar, which is the mass, and the axial current, which is the spin density — and the mass of a Majorana field is exactly the pairing of the field with its own conjugate. A caution that must be recorded: read with ordinary complex coefficients, a commuting c-number element satisfying the same condition gives the *opposite* pattern — its scalar pairing vanishes and its vector current does not — because the exchange carries no sign, so every bilinear is even, the antisymmetric contractions cancel, and the pattern inverts; the difference between the two cases is the anticommutativity alone.

Contrast with the Weyl field: an element of one value cannot carry the Dirac mass, since that term pairs the two values and so vanishes on it; the only mass it can carry is the self-pairing, available only when the field is not protected by a conserved charge.

### 5. Which conjugation is the charge conjugation

The algebra supplies four conjugations and the answer is one criterion, order: the quaternion conjugation ${}^{\natural}$ is $\mathbb{C}$-linear and order-reversing; the coefficient bar $\bar{\cdot}$ fixes the units and negates $i$, so it is a conjugate-linear *automorphism*; the Hermitian star $*={}^{\natural}\circ\bar{\cdot}$ is conjugate-linear and order-reversing. The bar is the only conjugate-linear automorphism, so it is the one that can be the charge conjugation, and the phase placed in front of it is convention.

### 6. The neutrino: what is derived and what is transcribed

The neutrino is electrically neutral, comes in three species and is left-handed in the charged-current interaction; from the Standard Model alone, a light neutrino cannot carry an ordinary Dirac mass with a Higgs doublet, because a right-handed partner is absent and a bare mass term would break the local symmetry, and its electromagnetic moments are unobservably small — proportional to the mass in the minimal extension and vanishing identically for a strictly self-conjugate field, since the only multiplier that can carry the moment is odd under the conjugation. The framework transcribes both facts and derives neither: the left-handedness is empirical.

What it does not supply: the mass matrix, the mixing angles, the phase, and the choice between the Dirac and Majorana mechanisms for a given species — those are measured. What it does supply is narrower and not small: it makes the choice a choice between two structures it carries, the Dirac mass being the linear pairing of the two values and the Majorana mass the antilinear self-pairing. The consequence is stated as it is: a Majorana mass conserves no fermion number and permits neutrinoless double beta decay, a Dirac mass conserves it and forbids the process. The see-saw carries the three objects the mechanism needs, a heavy self-conjugate state, a light one and a Dirac pairing, and derives none of the scales.

The sector split is not the Majorana real form: the operator does not preserve $\mathbb{B}_\Phi$, so the material/informational split is not the self-conjugacy. And the strongest objection — that the construction is a transcription, the operator written rather than derived and the mass inserted as a parameter — is answered the way the programme answers it everywhere: the kinematics is derived and the dynamics is imported, and the ledger classifies claims rather than concepts.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the equation is printed; the mass is the off-diagonal entry.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. Dirac, Weyl and Majorana are three conditions on one element — arbitrary with eight real components, one value with four, fixed by a conjugate-linear involution with four — so the framework needs no second carrier.
2. The charge conjugation is $\tilde\Xi_c=i\bar{\tilde\Xi}$, conjugate-linear, involutive, value-exchanging and commuting with the kinetic operator, whose four multipliers $\digamma_{\mathrm{frm},0}$ and $\digamma_{\mathrm{frm},k}$ are real with $\digamma_{\mathrm{frm},0}^2=-1$ and $\digamma_{\mathrm{frm},k}^2=+1$.
3. The Majorana condition $\tilde\Xi=i\bar{\tilde\Xi}$ ties each value to the conjugate of the other, propagates in time, and leaves the mass shell at $N=-m^2$, removing half the degrees of freedom and not the mass.
4. Of the bilinears, the scalar and the axial survive and the vector vanishes, so a self-conjugate field carries no fermion number — while a commuting element of the same fixed space shows the opposite pattern, the difference being the anticommutativity alone.
5. The coefficient bar is the charge conjugation because it is the only conjugate-linear automorphism, and the neutrino's left-handedness, masses, mixings and Dirac-versus-Majorana choice are transcribed from experiment rather than derived.

## One-Sentence Version

On one biquaternion element, Dirac is no condition, Weyl is one value absent and Majorana is invariance under the antilinear involution $i\bar{\cdot}$, which halves the field, keeps the mass shell, and extinguishes the vector current — leaving the framework the structure of the three fermions and none of their numbers.

## What This Simplification Omits

- The summary, notation table, further reading, the eight open questions, the section "Does the Material/Informational Split Help or Obstruct?" beyond its one-line verdict, the external geometric use of Majorana pairs in three-dimensional quantum gravity.

Kept: the claim and the programme's limit; the field's eight real components; the chirality operator with its two eigenvalues; the product rules; the column-versus-Pece warning; the full three-row condition table with the dimension argument; the three requirements on the charge conjugation; the self-conjugacy of the spinor module with $2\cong\bar2$; the four multipliers with both squares and the anticommutator; the operator, the sign vector and the $i^2=-1$ origin of the time sign; the conjugation with the $\mathcal{C}^2$ line; the condition and both value readings; the equation with $\nu_m=m$; the propagation argument with $D\delta=-m\delta$; the frequency-reversal remark; the mass-shell computation with $4\pi^2\nu_m^2$; the no-self-conjugate-mode argument; the two criteria for bilinears and all three results; the no-fermion-number reading; the commuting-element caution; the Weyl contrast; the four conjugations and the order criterion; the neutrino's empirical constraints and the vanishing moment; the not-supplied list; the double-beta-decay consequence; the see-saw one-liner; the sector-split verdict; and the transcription objection.

