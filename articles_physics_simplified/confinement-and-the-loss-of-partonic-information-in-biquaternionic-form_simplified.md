# __Confinement and the Loss of Partonic Information in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/confinement-and-the-loss-of-partonic-information-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Confinement, read information-theoretically, is a *loss* of partonic information: the triplet and adjoint labels are not redundant descriptions of one configuration but labels of a description the asymptotic theory does not contain, so the accessible algebra retains nothing of them and no re-description recovers them.

The contrast is with the redundancy of description, and the contrast is the point: the orbit is a redundancy — many descriptions of one configuration, a choice of representative recovering it, nothing lost — whereas the partonic labels are labels the asymptotic theory does not keep.

Four qualifications discipline the article. The order parameter is available to the framework: the Wilson loop is a holonomy of a connection in the material sector, traced in the informational realisation of the group, and this the algebra supplies exactly, so the loop's asymptotic behaviour and its information-theoretic reading can be written in the framework's own objects. The confinement mechanism is not available: no strong group, no $\mathrm{SU}(3)$, no three-dimensional internal module, no non-perturbative biquaternionic action, measure or regulator, hence no derivation of the area law, no string tension, no mass gap. The two confinement pictures are not the same object: the absent mechanism is the non-perturbative dynamics behind the loop, while the *bag* picture is a linear boundary condition on a field inside a bounded region, a boundary-value problem, and that the framework's own function theory does reach — the article keeps the two apart rather than letting "no mechanism" cover both. And the loss of partonic information is a statement in standard quantum field theory: what the framework contributes is the carrier on which the order parameter is built and the informational language in which the loss is described.

## The Load-Bearing Ideas

### 1. The order parameter and the two laws

$$
U(C)=\mathcal{P}\exp\Bigl(i\oint_C\sum_{\imath}\varepsilon_{\imath}A_{\imath}\,dx_{\imath}\Bigr),\qquad W(C)=2\operatorname{S}U(C),
$$

with $\varepsilon$ the corpus's plain weight, $\mathcal{P}$ the path ordering and the trace over the informational realisation; the exponent carries the factor $2\pi\varrho$ explicitly, the product of the charge and the inverse action, so it is a pure number with no charge set to one. The expectation

$$
\langle W(C)\rangle=\frac{\int\mathcal{D}\tilde A_\Phi\,W(C)\exp(iS[\tilde A_\Phi])}{\int\mathcal{D}\tilde A_\Phi\,\exp(iS[\tilde A_\Phi])}
$$

is averaged over material-sector configurations and traced over the informational realisation, so the order parameter is a two-sector bilinear. Two behaviours are possible for a large loop:

$$
\langle W(C)\rangle\sim\exp\bigl(-\mu_{\mathrm{prm}}\operatorname{perim}(C)\bigr)\ \text{(perimeter)},\qquad \langle W(C)\rangle\sim\exp\bigl(-\sigma\operatorname{area}(C)\bigr)\ \text{(area)},
$$

the perimeter law being a theory in which flux can spread and the sources are screened, the area law a confining theory with a flux tube, $\sigma$ the string tension. For a rectangular loop of width $L$ and extent $T$, $\langle W(C_{L\times T})\rangle\sim\exp(-iTV(L))$, so the area law corresponds to $V(L)=\sigma L$, a linearly rising potential, and the perimeter law to a potential flattening at large $L$.

### 2. The information cost, and its scaling

Define $I(C):=-\log|\langle W(C)\rangle|$ — the decay of the loop's modulus, hence the Euclidean cost, taken where the two laws hold as written with real exponents; in the Lorentzian sign pattern the rectangular loop is a pure phase of modulus one and the cost would vanish identically, the two cases being related by the analytic continuation $T\to-iT$. Then

$$
I(C)\simeq\mu_{\mathrm{prm}}\operatorname{perim}(C)\quad\text{or}\quad I(C)\simeq\sigma\operatorname{area}(C),
$$

and the two are distinguished not by the size of $I$ but by its scaling:

$$
I(C_{L\times T})\simeq\begin{cases}2\mu_{\mathrm{prm}}(L+T), & \text{perimeter},\\[2pt] \sigma LT, & \text{area}.\end{cases}
$$

At unit string tension, $I=LT$, the ratio $I/T$ took the values $1.000$, $2.000$, $4.000$ at $L=1,2,4$ for both $T=50$ and $T=100$, reproducing $\sigma L$ exactly; at $\mu_{\mathrm{prm}}=0.5$ per unit length, $I=0.5\cdot2(L+T)$, it took $1.020,1.040,1.080$ at $T=50$ and $1.010,1.020,1.040$ at $T=100$, approaching the constant $2\mu_{\mathrm{prm}}=1$ as $T$ grows and the $L/T$ correction vanishes. The two are therefore distinguishable by one number from the large-$T$ limit: constant in $L$, or proportional to $L$. Read information-theoretically, the area law says the cost is proportional to the area swept, not to its boundary: the tube stores information per unit length that does not decay with separation, and $\sigma$ is the information cost per unit separation per unit time; confinement is the statement that the cost is extensive in the enclosed region rather than in its boundary.

### 3. The parton labels and the vanishing accessible entropy

In the partonic description a quark transforms in the fundamental $\mathbf{3}$ and a gluon in the adjoint $\mathbf{8}$; in the confined phase the asymptotic observables are singlets and the cell labels are not observable at infinity — a superselection structure, since the observable algebra at infinity commutes with the eight generators. Two features must be separated, and only one is a loss: the vanishing of the total strong charge is a restriction on the state space, not a channel; the individual parton indices inside a hadron are not labels on the asymptotic state space at all, and that non-invertibility is the loss.

One qualification keeps the model honest: the strong group in QCD is local, and a rigid rotation is the constant member of it, acting trivially on the physical subspace where the Gauss law is imposed — so the superselection statement is about the algebra of group-invariant operators, not about physical rotations. The model that follows does not use the strong group at all; it uses the framework's own internal charge in the informational sector, for which the rotation is a genuine transformation, the framework's own symmetry group being the abelian central phase, which conjugates every element trivially.

Let the charge along $\vec u$ be the Hermitian element $\vec u\cdot\vec S$ of $\mathbb{B}_\Psi$, with spin in units of $\frac{1}{2\pi}$, so that rotation is rotor conjugation $\tilde\varkappa_\Psi\mapsto U\tilde\varkappa_\Psi U^{*}$ with $U$ a real unit quaternion, $U^{*}=U^{-1}$. The accessible state is the restriction to observables commuting with the charge — the dephasing of the Bloch vector along the axis,

$$
\vec s_\Psi\longmapsto(\vec s_\Psi\cdot\vec u)\,\vec u,
$$

the projection onto the axis, the full-dephasing limit — and two states differing by a charge rotation have the same accessible state,

$$
\vec s_\Psi\cdot\vec u=(\mathsf{R}_{\vec u}(\theta)\vec s_\Psi)\cdot\vec u,
$$

because the rotation preserves the component along $\vec u$; their full relative entropy is generally positive while the relative entropy of their accessible restrictions vanishes. The relative entropy is $S(\tilde\varkappa_{\Psi,1}\|\tilde\varkappa_{\Psi,2})=2\operatorname{S}\tilde\varkappa_{\Psi,1}(\log\tilde\varkappa_{\Psi,1}-\log\tilde\varkappa_{\Psi,2})$, evaluated on explicit states: with $\vec s_\Psi=(0.5,-0.3,0.4)$ and a charge rotation about $\vec u=(0,0,1)$ by $1.1$ radians, the full relative entropy was $0.231562$ while the accessible one vanished.

So the thesis in its sharpest form: a rotation by the framework's charge is not a redundancy — it changes the state, and the full relative entropy detects the change — but the change is invisible to the accessible algebra, which is the whole of what survives to asymptotic observation; the information lost is exactly the component along the unobservable charge directions.

### 4. Loss, not redundancy

A local rotation is implemented by the central phase, central and of unit modulus, so it fixes the state itself, $\tilde\varkappa_\Psi\mapsto\alpha\tilde\varkappa_\Psi\alpha^{*}=\tilde\varkappa_\Psi$, and not merely its restriction: the two descriptions are two ways of writing one state, and the coincidence is exact rather than a projection. A charge rotation also acts by a $*$-unitary map, but the accessible algebra is a proper subalgebra and the projection is not trivial. In the redundancy case the fibre is a group orbit and a representative recovers the configuration, locality of the choice being the only obstruction; in the confinement case the fibre contains partonic configurations no asymptotic operation distinguishes, and the obstruction is the spectrum itself — redundancy is a property of the description, loss a property of the theory.

### 5. The parton picture is an ultraviolet description

The parton picture is a description at a resolution, not of a hadron at rest: the distributions are functions of momentum transfer and the coupling runs, weak at short distances where partons are resolved and strong at long distances where resolution fails — the partonic information is ultraviolet data and confinement is its infrared fate.

The framework's renormalisation-group article reaches the non-abelian case and reproduces

$$
\beta_g=-\frac{g^3}{16\pi^2}b_0,\qquad b_0=\frac{11}{3}C_2(G)-\frac{2}{3}\sum_{\text{Weyl}}T(r),
$$

with $C_2(G)=N$ and the QCD coefficient $b_0=11-\tfrac23N_f$ for $SU(3)$ — but it states plainly that the symmetry group, matter content, action, measure and regulator are inputs and that the beta functions are transcriptions, the flow acting on central scalars with the natural sharp cutoff on the central norm $\tilde P_\Phi\tilde P_\Phi^{\natural}$. On general grounds the flow is a completely positive trace-preserving map, and relative entropy is monotone:

$$
S\bigl(\Xi(\tilde\varkappa_{\Psi,1})\,\big\|\,\Xi(\tilde\varkappa_{\Psi,2})\bigr)\leq S(\tilde\varkappa_{\Psi,1}\|\tilde\varkappa_{\Psi,2}),
$$

the precise sense in which the flow loses information; when the image is a proper subalgebra the inequality can be strict, and the left side vanishes whenever two states share an image. The confinement statement is that the infrared map has the adjoint directions in its kernel — and what the framework cannot supply is the map itself, because it has no strong group and no non-perturbative action.

### 6. Confinement as an effectively lossy channel

Let $\mathcal{M}$ be the algebra carrying the strong action and $\mathcal{N}\subset\mathcal{M}$ the strong-neutral subalgebra, the fixed points of the group rotations; the conditional expectation onto the fixed points,

$$
E:\mathcal{M}\to\mathcal{N},\qquad E(\tilde Q)=\int_GdU\,U\tilde Q U^{-1},
$$

averaging over the strong group with its normalised Haar measure, is a completely positive unital map that fixes its image, $E\circ E=E$ — the singlet projection, and the natural model of what the asymptotic description retains. Applied to a state it discards exactly the off-diagonal coherences of the spatial block, so

$$
S\bigl(E(\tilde\varkappa_{\Psi,1})\,\big\|\,E(\tilde\varkappa_{\Psi,2})\bigr)\leq S(\tilde\varkappa_{\Psi,1}\|\tilde\varkappa_{\Psi,2}),
$$

with the left side vanishing whenever two states share an image and strict for any two distinct states the averaging identifies — in particular for two related by a group rotation and not equal.

The comparison with decoherence: decoherence is a dynamical process in which an environment entangles and coherences decay, the information delocalised into correlations and in principle recoverable, the projection effective and not fundamental; confinement is a spectral statement, the non-singlet states absent from the asymptotic spectrum, so there is no non-singlet environment to store the index and no larger system to recover it from, and the projection is the restriction to what exists asymptotically. The formal structure — a channel fixing a subalgebra — is shared, which is why the decoherence article is the closest written model; the physical content differs: decoherence loses *phase coherence* into an environment, confinement loses the *labels* from the spectrum.

### 7. The mass gap and the correlation length

Confinement is tied to a mass gap: the Osterwalder–Seiler result, cited as standard, is that a theory whose loops obey an area law has no massless excitation, the link being that a massless non-singlet state would be an unconfined long-range strong field. Let $O$ be a local operator of the singlet sector; its connected two-point function decays at the rate of the lightest intermediate state,

$$
\bigl\langle O(x)O(y)\bigr\rangle_c\sim\exp(-m|x-y|)\quad\text{as }|x-y|\to\infty,
$$

with $m$ the lightest mass, so the correlation length is $\zeta=1/m$; beyond $\zeta$ even singlet correlations are lost, a local measurement cannot learn the configuration of a distant source, and what survives is the global information — the string between the sources. The two ways information fails to propagate differ: the area law is a statement about the *energy* of separated sources, growing with separation, so they cannot be pulled apart; the gap is a statement about the *decay of correlations*, the singlet sector correlated only over a finite distance. What is not claimed: whether the relative entropy between two configurations differing in a distant triplet measurement inherits precisely the scale $\zeta$ is not settled here; Pinsker's bound $S(\rho\|\sigma)\geq\tfrac12\|\rho-\sigma\|_1^2$ runs from relative entropy down to trace distance, forcing states with small relative entropy to be close and hence hard to distinguish by any observable, and it says nothing about the converse.

### 8. The framework's ceiling, and the second picture

The order parameter is the framework's own construction: a material one-form $\tilde A_\Phi\in\mathbb{B}_\Phi$ integrated along the curve, exponentiated into the informational realisation, traced as twice the scalar part — a $\mathbb{B}_\Psi$ reading of an object whose logarithm lies in $\mathbb{B}_\Phi$. What the framework cannot supply is the theory whose order parameter the loop is: the compact group available is

$$
\mathrm{U}(2)=\bigl(\mathrm{U}(1)\times\mathrm{SU}(2)\bigr)/\mathbb{Z}_2,\qquad \mathfrak{u}(2)=\mathfrak{u}(1)\oplus\mathfrak{su}(2),\qquad \dim_{\mathbb{R}}=4,
$$

with $\mathbb{B}$ simple and its unique simple module of complex dimension two, so every $\mathbb{B}$-module has complex dimension $2k$ and no three-dimensional internal module exists. The consequence is direct: the partonic information whose loss confinement describes is not present in the framework at all, so the framework's loss statement is about a carrier that has no cell labels to lose.

The second picture: in the bag model the hadron is a bounded region $\Omega$ and the non-singlet field obeys a linear boundary condition on $\partial\Omega$ — a ban on the flow through the surface —

$$
\tilde p=P_\alpha\tilde p=S_+\tilde p\qquad\text{on }\partial\Omega,
$$

so a linear bag model becomes a boundary singular integral equation for the biquaternionic operator $D_\alpha$, and the solvability and Fredholmness of the bag become properties of that equation. What this changes: the corpus's ledger must distinguish the two pictures — the loop it can place but not evaluate, the bag condition it can both state and attack with its own function theory. What it does not change: the bag model is not a strong-interaction theory either — it assumes the confining region, fixes no strong group, yields no area law, its fields are a $\mathrm{U}(2)$-like transcription, and the model is imported from nuclear physics; the strong-group obstacle remains for the other picture.

## Five-Sentence Summary

1. The Wilson loop is a two-sector bilinear whose cost $I(C)=-\log|\langle W(C)\rangle|$ scales as $2\mu_{\mathrm{prm}}(L+T)$ under a perimeter law or $\sigma LT$ under an area law, verified at $I/T=1.000,2.000,4.000$ for $L=1,2,4$ and at $1.020,1.040,1.080$ approaching $2\mu_{\mathrm{prm}}=1$.
2. The parton labels are superselected, and on the framework's own informational sector a charge rotation changes the state — full relative entropy $0.231562$ for $\vec s_\Psi=(0.5,-0.3,0.4)$ rotated $1.1$ rad about $(0,0,1)$ — while the accessible relative entropy, the dephasing along the axis, vanishes.
3. That makes confinement a loss rather than a redundancy: a central phase fixes the state exactly, whereas the charge rotation is invisible to the accessible algebra which is all that survives asymptotically.
4. The parton picture is ultraviolet data, the flow is a completely positive trace-preserving map with relative entropy monotone under it, and confinement is modelled by the singlet conditional expectation, a projection that discards off-diagonal coherences and differs from decoherence in that no environment holds the labels.
5. The gap $\zeta=1/m$ and the area law are two faces of the same loss; the framework houses the loop and, in the bag picture, a boundary value problem for $D_\alpha$, but not the strong group, the area law, the string tension or the mass gap.

## One-Sentence Version

Confinement is the loss of partonic labels from the asymptotic algebra — detected as a vanishing accessible relative entropy where the full one is positive, and as correlations dying beyond $\zeta=1/m$ — with the framework supplying only the loop as a two-sector bilinear and the bag's boundary problem, never the confining dynamics.

## What This Simplification Omits

- The summary, the notation table, further reading and the companion-article list; the open questions; the full bag-model reduction (§"Two Dirac Equations", "The Linear Bag Model", "The Biquaternionic Reduction", "The Mass Shell Is the Zero-Divisor Condition") beyond its stated outcome; and the discussion of the Higgs erasure case.

Kept: the claim and the redundancy contrast; all four qualifications with the loop/mechanism/bag separation; the $U(C)$ and $W(C)$ display with $\varepsilon$, $\mathcal{P}$, the trace and $2\pi\varrho$; the expectation display; the perimeter and area laws with $\mu_{\mathrm{prm}}$ and $\sigma$; the rectangular-loop relation $\exp(-iTV(L))$ and $V(L)=\sigma L$; the $I(C)$ definition with the Euclidean/Minkowski analytic continuation; the piecewise $I(C_{L\times T})$ display; the numerical ratios $1.000,2.000,4.000$ and $1.020,1.040,1.080$ with $T=50,100$ and $2\mu_{\mathrm{prm}}=1$; the extensive-versus-boundary reading of $\sigma$; the $\mathbf{3}$ and $\mathbf{8}$ labels and the two-feature separation; the locality and Gauss-law qualification; the framework-charge model with $\vec u\cdot\vec S$, $\frac{1}{2\pi}$, rotor conjugation and $U^{*}=U^{-1}$; the dephasing map and the boxed equality with $\mathsf{R}_{\vec u}(\theta)$; the relative-entropy formula and the $0.231562$ evaluation; the loss-not-redundancy paragraph with $\alpha$; the ultraviolet reading; the beta-function display with $b_0=11-\tfrac23N_f$ and the transcription caveat; the monotonicity inequality; the conditional expectation with its Haar average and $E\circ E=E$; the channel inequality; the decoherence/deconfinement contrast; the Osterwalder–Seiler result; the correlator display with $\zeta=1/m$; the area-law-versus-gap distinction; the Pinsker remark and the unclaimed scale; the loop's two-sector construction; the $\mathrm{U}(2)$ ceiling display with $\dim_{\mathbb{R}}=4$ and even complex dimension; the bag boundary condition display with $P_\alpha$, $S_+$ and $D_\alpha$; and the what-this-changes/what-it-does-not ledger.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the confining flux, and the projection read is the lost label.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
