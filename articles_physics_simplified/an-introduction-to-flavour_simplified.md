# __An Introduction to Flavour: Mass, Lifetime, Decay Pattern, the Three Handles (simplified)__

----> <a href="../articles_physics/an-introduction-to-flavour.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The tripling of the particle table produces exactly three differences between generations — mass, lifetime and decay pattern — and only the first is independent: given the three masses of a sector, the lifetimes and the decay patterns follow, while no symmetry measurement can distinguish the copies at all, because the copy index is the commutant of the algebra and the sector is blind to it.

## The Load-Bearing Ideas

### 1. Three words, used precisely

- Generation is the index — the column of the particle table, taking the values one, two and three.
- Flavour is the basis — the label in which the mass matrix is not diagonal, and the label a charged current can change and a neutral current cannot.
- Family is the informal word for the set of three columns taken together, and it carries no technical content.

A generation is a bookkeeping device that is always diagonal; a flavour is a basis that can be misaligned with the mass basis, and the misalignment is what makes oscillation and mixing possible. The vocabulary is the weak sector's: this model has a two-valued copy index and no generation label — its sixteen fields are eight, counted twice, and the copy index is the weak-doublet slot. The three-column data therefore describe the weak sector below $M_{\mathrm{VR}}$, and what this article establishes is why no symmetry measurement could ever explain the columns, which is a statement about the group.

### 2. The index is inert: one line of algebra, and everything follows

Let the fermions of a sector be the module $S$ of the symmetry group, and let a copy index of dimension $n$ multiply it: $S\to S\otimes\mathbb{C}^n$ with $\tilde Q\cdot(\Xi\otimes f)=(\tilde Q\cdot\Xi)\otimes f$. Every operator the model builds from the symmetry group is therefore $O\otimes\mathbb{1}_n$, and the operators that commute with the whole algebra are all of $M_n(\mathbb{C})$: the index factor is the commutant, and nothing in the algebra selects a direction inside it. In this model $S$ is the sixteen and $n=2$:

$$
Q\otimes\mathbb{1}_2=\begin{pmatrix}q&0\\0&q\end{pmatrix},\qquad [X\otimes\mathbb{1}_2,\ \mathbb{1}_4\otimes M]=0\ \ \text{for every }M ,
$$

so the copy index carries a global $\mathrm{U}(2)$ that the sector cannot see.

Three consequences organise everything else. No symmetry measurement distinguishes the copies — a charge measurement returns $q$ twice, and the copies are distinguished only by mass; that is the structural fact the whole of flavour rests on, visible here in a $2\times2$ matrix. No connection changes the index at tree level — a connection vertex is $\mathbb{1}_n$ on the index, a vertex joining two sectors is $X^{\dagger}Y$, and only a vertex that changes the sector can leave a misalignment — and in this model there is no such vertex at all, because no generator carries $\alpha$; the misalignment exists only below $M_{\mathrm{VR}}$, where a charged current joins two doublet slots. The only free object in the sector is the Yukawa matrix — since no generator distinguishes the copies, the difference must sit where the algebra does not constrain, and that place holds two numbers.

The symbols to avoid: writing $\mathbf{16}\otimes\mathbb{C}^3$ and multiplying a weak-isospin generator into family space imports the weak sector — the $\mathbf{16}$ is not a representation of $\mathfrak{su}(4)$ and no weak-isospin generator is one of the fifteen; the theorem survives the translation, the symbols do not.

### 3. The three handles, and only one of them is independent

| handle | what it is | independent? |
|---|---|---|
| mass | the eigenvalues of the Yukawa matrix ($3\times3$ below $M_{\mathrm{VR}}$; $2\times2$ here) | yes, one arbitrary matrix |
| lifetime | the inverse width | no, a function of the mass |
| decay pattern | which channels are open | no, a function of the mass |

A width is fixed once the mass is known and the open channels are counted, and the open channels are fixed by the same mass against the thresholds of the possible final states — so lifetime and decay pattern are the mass seen at two coarser resolutions, and the flavour sector contains one free object rather than three. Stated checkably: given the three masses, the three lifetimes and the three decay patterns follow; given the three lifetimes, the three masses do not.

### 4. Mass: the column the model does not compute

The masses are input. Nine belong to electrically charged fermions and are measured directly; the three neutrino masses are bounded rather than measured. The charged set spans five orders of magnitude in each sector:

$$
\frac{m_\mu}{m_e}=206.77,\qquad \frac{m_\tau}{m_\mu}=16.82,\qquad \frac{m_t}{m_u}=7.99\times10^{4}.
$$

The mass matrix is the Yukawa matrix times the scalar's value, $m_i=y_iv/\sqrt2$ in the basis where $Y$ is diagonal; the matrix is a generic complex $3\times3$, $Y=U\operatorname{diag}(y_1,y_2,y_3)V^{\dagger}$. Nine complex entries are eighteen real numbers; field redefinitions remove nine, leaving nine invariant combinations — three masses, three angles and three phases. For one sector alone only the three masses are observable, because the angles and phases can be absorbed into the fields; comparing two sectors leaves four, since the relative rotation $V_{\mathrm{CKM}}=W_u^{\dagger}W_d$ carries three angles and one phase.

The negative result is the headline: a generic matrix has no preferred spectrum, so the hierarchy $1:206.8:3477$ is as unexplained here as in the Standard Model — nothing in the model prefers one set of eigenvalues to another, and no argument selects the observed set. Two structural remarks do belong to the model: the right-handed neutrino slot exists, so the seesaw needs no field the model does not already have; and because the scalar sector is fixed and small, the number of Yukawa matrices is finite and small — though small is not the same as few. Also underived: the three charged-lepton masses, the three up-type, the three down-type, quark mixing (three angles, one phase) and lepton mixing (three angles, one Dirac and two Majorana phases).

### 5. Lifetime: the one relation phase space computes

A lifetime is the inverse width, $\tau=h/(2\pi\Gamma)$, and for the muon and the tau the final state is the same and the parent mass is far above every threshold, so the width scales as the fifth power of the parent mass:

$$
\frac{\Gamma(\tau\to e\bar\xi_{\mathrm{neu},e}\xi_{\mathrm{neu},\tau})}{\Gamma(\mu\to e\bar\xi_{\mathrm{neu},e}\xi_{\mathrm{neu},\imath})}=\left(\frac{m_\tau}{m_\mu}\right)^5,\qquad (16.817)^5=1.3451\times10^{6},
$$

and from $\tau_\tau=2.903\times10^{-13}\ \mathrm{s}$, the electronic branching $0.1782$ and the muon lifetime $2.1969811\times10^{-6}\ \mathrm{s}$:

$$
\frac{\Gamma(\tau\to e\bar\xi_{\mathrm{neu}}\xi_{\mathrm{neu}})}{\Gamma(\mu\to\mathrm{all})}=\frac{0.1782\times h/2.903\times10^{-13}}{h/2.1969811\times10^{-6}}=1.3486\times10^{6}.
$$

The numerator is a partial width and the denominator a total one, legitimate only because the muon has one channel. The two agree to $0.26$ parts in a thousand: the fifth power is confirmed, and what it confirms is that the lifetime difference between the muon and the tau is nothing but the mass difference — two of the three handles are one handle.

The same shift applied to quarks fails, and the failure is informative: $(m_c/m_s)^5=4.65\times10^5$ against $\tau_s/\tau_c=8.98\times10^{-11}/1.03\times10^{-12}=87$ — four orders of magnitude apart, because the final states are not the same: a strange quark decays to three bodies with a small release, a charm quark has channels a strange quark does not. The fifth-power law assumes a common final state and a mass far above threshold, so the check tests the assumption as much as the arithmetic; it holds where the assumption holds and fails where it does not. The three lifetimes in one line: the tau lives $2.90\times10^{-13}\ \mathrm{s}$, the muon $2.20\times10^{-6}\ \mathrm{s}$, the electron forever — seven orders of magnitude, all of it the mass ratio to the fifth power, none of it a new parameter. The top is the extreme case: its width is so large that it decays before it can hadronise, at about $5\times10^{-25}\ \mathrm{s}$, an order of magnitude shorter than the hadronisation time — a particle that decays before it dresses is the cleanest demonstration that its lifetime is its mass.

### 6. Decay pattern: the mass column filtered through the conservation laws

Charge, the triplet index and $B-L$ are conserved, so a channel opens exactly when the quantum numbers match and the kinematics allow it. The muon has one channel, $e\bar\xi_{\mathrm{neu},e}\xi_{\mathrm{neu},\imath}$, because $m_\mu$ lies below every hadronic threshold; the tau has many because $m_\tau$ lies above the two-pion threshold; the top has only $Wb$, because the charged current is the only route and $m_t>m_W+m_b$. For the tau roughly $17.8$ per cent electronic and $17.4$ per cent muonic with the rest hadronic — a distribution rather than a number, which is why a single tau event is identified by its topology and not by its mass. The muon's single channel is why it is the cleanest laboratory: one final state, one width, one lifetime, no channel-dependent correction, and every precision statement about lepton universality is a statement about that one channel. Production is the other half: strong and electromagnetic production conserve the label, so a flavour is made in pairs ($e^+e^-\to\mu^+\mu_-$, $\to c\bar c$, $\to b\bar b$), which is why the thresholds that reveal a new flavour are pair thresholds.

### 7. Sameness: the one sharp prediction, and the one measured change of flavour

Because the three columns couple identically, the $Z$ must decay into $e^+e^-$, $\mu_+\mu_-$ and $\tau_+\tau_-$ at the same rate. Measured at LEP: widths $1.3456\times10^{-11}$, $1.3457\times10^{-11}$ and $1.3472\times10^{-11}\ \mathrm{J}$, ratios $1$, $1.00011$ and $1.00121$ — two parts in a thousand on a quantity the model says is exactly equal, with the residual understood as mass-dependent radiation, so the agreement is complete. A precision note: what LEP measures directly are ratios of partial widths, and the widths in joules are extracted from those ratios under the standard model's own couplings — the ratio column is the test and the width column the presentation. This is the model's only sharp prediction in this sector, a prediction of sameness rather than of a number, and it deserves emphasis because a model in which the three columns coupled differently would pass every other test here and fail this one.

Neutrino oscillation is the only measured change of flavour, and it exists because the neutrino mass matrix cannot be rotated away: for the charged leptons the rotation $V$ in $Y=U\operatorname{diag}(y)V^{\dagger}$ is a field redefinition (in this frame one factor of the leptoquark mixing $K$), but for Majorana neutrinos the same rotation leaves a physical residue:

$$
P(\xi_{\mathrm{neu},e}\to\xi_{\mathrm{neu},\imath})=\sin^22\theta\,\sin^2\Bigl(\frac{\Delta m^2L}{4E}\Bigr).
$$

The formula needs two things — a non-degenerate mass column, $\Delta m^2\ne0$, and a misaligned basis, $\theta\ne0$ — and both are properties of the Yukawa matrix and of nothing else. Oscillation is therefore not an exception to the model's flavour blindness but its sharpest confirmation, since the blindness is exactly what makes the misalignment the only available source. It is also the only place where a flavour label changes during propagation, with neither a charged current nor a loop involved.

### 8. Negative results, and one thing not settled

- The number three is not derived — the multiplicity is free, and the algebra permits any number of generations; what fixes three is measurement: the $Z$ invisible width gives $N_\nu=2.984\pm0.008$, big-bang nucleosynthesis gives $N_{\mathrm{eff}}\approx3$, and direct search closes the rest. CP violation requires at least three generations, a necessary and not sufficient condition — with three, the phase and angles must also be non-zero, which the measured Jarlskog invariant says they are.
- No mass is derived — the three masses of a sector are the eigenvalues of an arbitrary matrix; the hierarchy $1:206.8:3477$ is input.
- No mixing angle and no phase is derived — nine of the eighteen real parameters survive and all nine are measured.
- Flavour-changing neutral currents of the neutral connections are absent at tree level — a prediction rather than a gap, and its test is the LEP table above; a leptoquark exchange is not one of them, since it carries a triplet index and charge, and the tree-level kaon channel is its business.

One thing the model does not settle: the leptoquarks carry one coupling for every generation, so in the symmetry basis their vertex has no generation index. Whether that survives diagonalisation is a question about the Yukawa sector — this model has one Yukawa matrix, so its two sectors are aligned and no generation change exists at all, while a second matrix below $M_{\mathrm{VR}}$ would leave a mixing matrix the corpus does not write. The model therefore cannot say whether charged-lepton flavour is violated — the opposite of the mass problem: it cannot say why the masses differ, and it can say that the bosons do not care that they do.

## Five-Sentence Summary

1. Generation is the index, flavour is the basis misaligned with the mass basis, and family is informal; the model has a two-valued copy index and no generation label, so the three columns are the weak sector's data.
2. The index is inert by one line of algebra — operators are $O\otimes\mathbb{1}_n$ and the index factor is the commutant $M_n(\mathbb{C})$ — so no symmetry measurement distinguishes the copies, no tree-level connection changes the index, and only the Yukawa matrix is free.
3. Of the three handles only mass is independent; lifetime and decay pattern are the mass seen at coarser resolution, and the relation is confirmed by the fifth-power law, $(16.817)^5=1.3451\times10^6$ against the measured $1.3486\times10^6$, agreeing to $0.26$ parts in a thousand.
4. The masses themselves are not computed — nine invariant parameters from a generic $3\times3$ Yukawa matrix, the hierarchy $1:206.8:3477$ unexplained — while the sameness of the three $Z$ widths tests the blindness at the level of two parts in a thousand.
5. Oscillation is the one measured change of flavour and confirms the blindness, and the article derives neither the number three, nor any mass, nor any mixing angle or phase, while predicting the absence of tree-level flavour-changing neutral currents.

## One-Sentence Version

Flavour is exhausted by three handles of which only the mass matrix is free, since the copy index is the algebra's commutant and invisible to every symmetry measurement, so the model predicts sameness and no tree-level flavour-changing neutral currents, computes no mass, angle or phase, and cannot even say whether charged-lepton flavour is violated.

## What This Simplification Omits

- The sixteen-row by twelve-column particle table with all masses and lifetimes, the table of how each handle is seen in a detector with its historical discoveries, the checks table, and the further reading.

Kept: the three words; the inertness theorem with its three consequences and the symbols to avoid; the three-handles table with the givenness direction; the Yukawa parameter count and every quoted ratio; the fifth-power check with both sides and the quark failure; the decay-pattern table in prose with the branching fractions and the pair-production point; the LEP widths and ratios; the oscillation formula and what it requires; and all four negative results plus the unsettled leptoquark question.
