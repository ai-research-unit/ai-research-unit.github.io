# __Internal Summary of the Electroweak Interaction__

## Introduction

**What this file is.** A compressed map of the menu section *Biquaternion Universe Electroweak Force*, thirty-one articles counted from the anchors of `physics.md` at the time of writing. It gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source article named in the section. The part is self-contained: nothing here requires the strong part or the category summary. Three articles of other parts are cited where this part uses them — `the-minimal-coupling-in-biquaternionic-form`, `non-abelian-connections-in-biquaternionic-form`, `the-standard-model-as-the-low-energy-phase` — and each of their claims is stated here rather than assumed.

**The five menu subsections, and where this file carries them.**

| Subsection | Articles | Sections of this file |
|---|---|---|
| Generalities | 7 | 1–5 |
| Spin 1 | 8 | 12–14, 16 |
| Spin 1/2 | 10 | 4, 9–11, 14 |
| Spin 0 | 5 | 6–8, 16 |
| Focus on informational aspects | 1 | 6 |

The five sum to thirty-one. A section appears in more than one row where it settles more than one kind of object: §4 carries the chiral wall and the letter law for both the group side and the fermion side, §14 the process level for both vectors and fermions, §16 the imported numbers for every sector, and §6 the breaking for the scalar side and for the one informational article.

**What the part does.** It **develops** one thing and **imports** everything else. Developed: the abelian minimal-coupling principle on the centre, the compact factor $\mathrm{SU}(2)\subset\mathbb{B}_{\Xi_{\mathrm{Hig}}}$ with its full non-abelian machinery, the exact chiral structure on the element, the Proca kinematics of the vector bosons, the abelian Higgs mechanism, and the flavour algebra that reads masses as singular values and mixing as a misalignment. Imported: the group $SU(2)_L\times\mathrm{U}(1)_Y$, the hypercharge table, the chiral assignment, the scalar doublet, the couplings, the angle and the masses. The part states which is which article by article, and that statement is its content.

**The single structural fact.**

$$
\boxed{\;\mathbb{B}_{\Xi_{\mathrm{Hig}}}=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2),\qquad \dim_{\mathbb{R}}\mathrm{U}(2)=4,\qquad
\mathrm{SU}(2)=\mathrm{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb{B}_{\Xi_{\mathrm{Hig}}}\;}
$$

**The non-trivial claim.** The compact algebra is four-dimensional and its group is $\mathrm{U}(2)$, so the electroweak *algebras* fit and the electroweak *theory* does not. The $\mathrm{SU}(2)$ present is the rotation group of space — the group of rotors of the spatial rotations, the double cover of $\mathrm{SO}(3)$ — not an internal isospin. The dimension match of four directions is a match of counts, not of kinds: three spacetime and one internal, where the Standard Model has four internal. The $\mathrm{U}(1)$ present is the central phase, which is vector-like and therefore cannot be $Y$.

**Why the split is a theorem and not a lapse.** Representation is fixed by spin. The symmetry group is the spin group, so a field cannot carry a representation chosen independently of its spin. The Standard Model needs the two independent; this framework forbids the separation. Three of the four mismatches in the part reduce to that one sentence.

**The letter, after the migration.** The group keeps its name. It is $SU(2)$, and the biquaternion statement is that $SU(2)$ **is** the spin group of the spatial rotations: $\mathrm{SU}(2)=\mathrm{Spin}(3)=S^3$, the unit real quaternions under multiplication, acting on a vector by the two-sided map $\tilde u\vec v\tilde u^{*}$. The identity is not an embedding and not an analogy, and it is the reason the part can use the algebra instead of a matrix display. Each article names $SU(2)$ where the group is introduced, states the identification in the same sentence, and then writes the rotor, $\mathrm{Sd}$, $L_{\tilde u}$ and $\vec e_a$ where the rotor does the work; the convention is fixed once in `articles_physics/representation-is-a-function-of-spin.md`, §*The Rotor Conventions*. Four consequences run through the part:

- **$SU(2)$ acts on the algebra by several operators, and a connection field gets one of them.** The four are $\mathrm{Sd}$, the Hermitian pair; $\operatorname{Ad}$, the conjugation; $\operatorname{ad}$, the commutator; and $L$, the left multiplication. A connection on a carrier gets $L$, which is why the carrier is a minimal left ideal and the action is one-sided.

- **The group is a quotient.** The electroweak group is $(\mathrm{SU}(2)\times S^1)/\{\pm e_t\}$, not the product. The compact factor and the centre share the two points $\pm e_t$, and that sharing is the parity lock $q\equiv2j\pmod 2$ — the group-theoretic source of the half-angle obstruction.
- **The action is one-sided.** A connection field acts by left multiplication, $L_{\tilde u}$, so the carrier is a minimal left ideal of dimension two and the action cannot be made two-sided. The chirality operator of the EDM article is a right multiplication precisely because the left side is taken.
- **The scalar is central.** The framework's scalar is a central singlet, so it cannot break the non-abelian factor; the abelian mechanism is the one the algebra carries.

**The rotor is used, not only named.** The condition on the part is that the equivalence of $SU(2)$ to a spatial rotor is explained **and** used. Measured over the thirty-one articles: the group is named in twenty-nine, the two exceptions being `the-lagrangian-and-the-stueckelberg-mechanism` and `the-lagrangian-and-the-higgs-field`, and the word *rotor* occurs in twenty-two. Of the twenty-nine that name the group, fifteen then use the rotor — $\mathrm{Sd}$, $L_{\tilde u}$, $\operatorname{Ad}$, or an element $\tilde u$ — and the other fourteen compute on the inherited model, where no rotor acts.

**Where it is named and not used, and why that is correct.** Thirteen articles compute on the model the framework inherits and their object is a mixing matrix, a numerical coefficient or a count of states, so no rotor acts in them: the hypercharge assignment, the Coleman–Weinberg potential, the oblique parameters, the anomaly sums, the neutrino and the Majorana equation, the seesaw, the CKM and the PMNS matrices, the meson closure test, the $W$ and $Z$, the Weinberg angle, and the weak current. Writing $\tilde u$ into a $3\times3$ CKM multiplication would decorate the sentence and not the argument. What they owe is the explanation, and each carries it in the paragraph that introduces the group.

**The one-sentence version.** The part reaches the electroweak kinematics, its algebra, its self-couplings and its abelian scalar mechanism; it imports its group, its quantum numbers, its angle and its masses; and it records the difference rather than blurring it.

**The four bands, and the count.** The part is cut by spin inside the part, because it is one of the two parts of the category that use all four spins.

| Band | Articles | Settles |
|---|---|---|
| Generalities | 6 | the group and the hypercharge table, the quotient and the parity lock, the $\mathrm{U}(2)$ reach and the chiral wall, the centre bound, representation as a function of spin, the one-sided carrier |
| Spin $0$ | 6 | the Higgs mechanism, the doublet and the breaking, the doublet's action, the effective potential, custodial symmetry and $\rho$, the oblique parameters |
| Spin $\tfrac12$ | 12 | chiral fermions, anomalies, the Fujikawa measure, the neutrino, the Majorana equation, the seesaw, the EDM, left–right fermions, the Yukawa sector, CKM, PMNS, meson mixing |
| Spin $1$ | 9 | fixing, the $W$ and $Z$, the $W$–$Z$ action, the Weinberg angle and the $Z$ coupling, the weak interaction, the contact action, Stueckelberg, the Stueckelberg action, the action of the whole sector in both phases |

**The band counts come from the anchors, and they are $6+6+12+9=33$.** The bands are the menu's four `####` blocks; the fifth `####` block of the part, *Focus on informational aspects*, belongs to another part. An earlier version of this table gave $7$ and $8$, which also sums to thirty-three and hid the exchange: *The Lagrangian and the Electroweak Theory* sits in the spin-$1$ block, not in the Generalities.

**Four articles of the part are the sector's ledger; the rest compute.** *The Standard Model … The U(2) Ceiling*, *Electroweak Theory … The U(2) Reach and the Chiral Wall*, *The Extension of the Central Phase* and *Representation Is a Function of Spin* set the boundary. The spin-$0$ and spin-$\tfrac12$ blocks compute on top of it. A reader who needs the verdict reads §1, §2, §4, §5 and §15; a reader who needs a number reads the rest.

**A trap recorded at the top.** Nine of the part's articles are computations about *the model the framework inherits*, not about the framework: the hypercharge solution, the doublet potential, the oblique parameters and the flavour counts, and the five actions of §16. They are exact and they are not derivations. The article in each case says so; this file repeats it so a compressed reading cannot promote them.

## 1. The Group, the Centre and the Split on the Element

**Two minimal-coupling principles, one algebra.** The abelian one is localisation of the central phase; the non-abelian one runs on the compact factor inside the material sector.

$$
\mathrm{U}(1)=\{\lambda=\exp(i\theta_{\mathrm{cen}}):\theta_{\mathrm{cen}}\in\mathbb{R}\}\subset\mathbb{B}_{C},
\qquad
\tilde A_{\Xi_{\mathrm{Hig}},2}=\tilde A_{\Xi_{\mathrm{Hig}}}-\tilde\nabla_{\Xi_{\mathrm{Hig}}}\Gamma,
\qquad
D=\tilde\nabla_{\Xi_{\mathrm{Hig}}}+2\pi\,i\,ϙ\tilde A_{\Xi_{\mathrm{Hig}}},
$$

$$
\boxed{\;[e_a,e_b]=2\,\varepsilon_{abc}\,e_c,\qquad T_a=\tfrac12 e_a,\quad [T_a,T_b]=\varepsilon_{abc}T_c,\quad 2\,\mathrm{Sc}(T_aT_b)=-\tfrac12\delta_{ab}\;}
$$

**The non-trivial claim.** The global symmetry available for free is the **centre**, so the only making local the algebra offers without enlargement is a central phase, and it gives a **vector-like** $\mathrm{U}(1)$: one charge for both sides of the element. The non-abelian factor is the span of the three letters with the quaternion commutator as its bracket, and its normalisation is fixed by the plain weight $2\,\mathrm{Sc}(T_aT_b)=-\tfrac12\delta_{ab}$, not chosen.

**Three grades, which the ceiling article states and the whole part obeys.** *Theorem*: the compact subalgebra of $\mathbb{B}$ has real dimension at most $4$; every $\mathbb{B}$-module has complex dimension divisible by two. *Interpretation*: that the first is a no-go of the Coleman–Mandula type — that a compact internal symmetry commuting with the Lorentz action is what the count excludes — is a reading, not a corollary. *Forbidden inference*: that the ceiling makes the Standard Model impossible in principle. A construction that enlarged the algebra, or reached the internal factors by another route, is untouched by the count. Mixing the three is how a framework acquires a reputation for claiming more than it proves.

**One member without a block.** `su2l-times-su2r-two-sides-six-generators-one-group` writes the left–right pair as one group with six generators; the section's quotient and parity lock carry its content and the article is the construction at length.

**Source.** `articles_physics/the-minimal-coupling-in-biquaternionic-form.md`, `articles_physics/non-abelian-connections-in-biquaternionic-form.md`, and *The Standard Model as the Low-Energy Phase*, an older article the restructuring cut — no live page carries it, and its argument survives only as the audit of the sector articles in §16 of the vacuum-restructuring summary. The line names it as history and writes no pointer, because no article holds the claim.

## 2. Representation Is a Function of Spin

**The table is the whole theorem.** The carrier is read from the spin, the representation from the carrier, and the model's need is compared to what the carrier admits.

| Spin | Carrier in the algebra | Representation of $\mathrm{Spin}(3)$ | What the model needs |
|---|---|---|---|
| $0$ | the line $\mathbb{R}e_t$ | trivial | a doublet |
| $\tfrac12$ | the minimal left ideal $S_+\cong\mathbb{C}^2$ | spinor, both letters alike | a doublet on one chirality only |
| $1$ | the vector part $\mathfrak{k}$ | adjoint | adjoint |

**The non-trivial claim.** One row out of three matches. The scalar row is trivial, so no doublet: the framework's scalar is central and a central action cannot break $\mathrm{SU}(2)$. The fermion row is a spinor with the two letters alike, so no chiral action: an action that applies the same element to both parts cannot charge them differently. The vector row is the adjoint, and the adjoint is exactly what a Yang–Mills field needs, which is why the vector-boson kinematics and self-couplings come out right while everything matter-side does not. The three obstructions of the part are one obstruction stated at three spins.

**What survives.** The abelian mechanism, because a central field can carry a $\mathrm{U}(1)$ charge. The framework therefore has a working abelian Higgs mechanism and no non-abelian one.

**Source.** `articles_physics/representation-is-a-function-of-spin.md`.

## 3. Hypercharge: Four Conditions, Three Rays

**The system, not the table.** The hypercharges of the fifteen fields of one generation are the solution of four equations: three linear and one cubic.

$$
\underbrace{2Y_Q-Y_u-Y_d=0}_{SU(3)_c^2\,\mathrm{U}(1)_Y},
\qquad
\underbrace{3Y_Q+Y_L=0}_{SU(2)_L^2\,\mathrm{U}(1)_Y},
$$

$$
\underbrace{6Y_Q-3Y_u-3Y_d+2Y_L-Y_e=0}_{\text{gravitational}},
\qquad
\underbrace{6Y_Q^3-3Y_u^3-3Y_d^3+2Y_L^3-Y_e^3=0}_{\mathrm{U}(1)_Y^3}.
$$

$$
M=\begin{pmatrix}2&-1&-1&0&0\\3&0&0&1&0\\6&-3&-3&2&-1\end{pmatrix},
\qquad
\mathbf p=(1,1,1,-3,-6),\qquad \mathbf q=(0,1,-1,0,0).
$$

**The non-trivial claim.** The linear part has rank three on five unknowns, so a two-parameter family survives, $Y_Q=p$, $Y_u=p+q$, $Y_d=p-q$, $Y_L=-3p$, $Y_e=-6p$; the cubic cuts it to **three rays**, and the observed charges ($p=\tfrac16$, $q=\tfrac12$) select the first. The second ray is the $u\leftrightarrow d$ relabelling; the third has $Y_Q=0$ and is anomaly-free but gives the wrong quark charges, so it is excluded **by measurement, not by consistency**. That is the precise content of "hypercharge is not arbitrary": two continuous parameters and one discrete choice, fixed by four conditions and three measured charges.

**Two traps.** The mixed writing — the minus-sign form applied to a conjugate hypercharge, or the plus-sign form to a table hypercharge — gives $\tfrac23$ instead of $0$. And the gravitational row is **not** a combination of the other two: removing it leaves $Y_e$ free.

**The Witten condition** constrains the same assignment, and it is the one place where the number of colours enters a consistency condition rather than a coupling: with an odd number of doublets the $\mathrm{SU}(2)$ global anomaly survives.

**Why the framework cannot supply it.** Not a bigger algebra and not a different group: what is needed is a generator whose **left action and right action differ**, so that the two sides of an element carry different charges. The corpus's operator chirality is a slot, and a slot is exactly such an object. That is §4.

**Source.** `articles_physics/the-electroweak-symmetry-group-and-the-hypercharge-assignment.md`.

## 4. The Chiral Wall and the Letter Law

**The letter is read, not carried.** Chirality is a basis operator, $\xi=-iR_{\mathrm{axf},\vec e_z}$, whose two values name the two parts. It is not a sign, a grading, a root, an idempotent, a Peirce component, an ideal or a Clifford element.

$$
\xi=-iR_{\mathrm{axf},\vec e_z},\qquad \xi\,Q=-i\,Q\,\vec e_z,
\qquad
b=\tfrac{ϙ_L+ϙ_R}{2}\,e_t-\tfrac{i}{2}(ϙ_R-ϙ_L)\,\vec e_z .
$$

**The letter law, which is the part's central obstruction.** A left multiplication keeps the letter of both parts, so an action $Q\mapsto aQ$ applies one element to the two parts and cannot give them separate charges, whatever $a$ is. Independent charges therefore need the **right** slot, and they need an element of two unequal values, because a right multiplication by an element of a single value multiplies both parts by the same factor. A central multiplier is the extreme case: it is the same factor on both sides, which is why the framework's own $\mathrm{U}(1)$ is vector-like.

**The mass selection rule.** The bilinear is

$$
b=\tfrac12(\varkappa_L+\varkappa_R)e_t-\tfrac{i}{2}(\varkappa_R-\varkappa_L)\vec e_z,
$$

and its consequence is the rule the whole flavour sector runs on: **a bare Dirac mass is invariant if and only if $\varkappa_L=\varkappa_R$**. A chiral mass term is therefore not forbidden by fiat; it is forbidden by the algebra, and the compensating object must carry the difference $\varkappa_L-\varkappa_R$, which is non-central.

**What would lift it.** A carrier that is not a left ideal — a two-slot structure, or an enlarged algebra on which the left action and the letter are independent. On a left ideal the letter is a right-multiplication eigenvalue and left multiplications commute with right multiplications, so nothing smaller lifts it.

**Source.** `articles_physics/chiral-fermions-in-the-biquaternion-framework.md`, `articles_physics/the-connection-carrier-of-the-material-sector-why-the-action-is-one-sided.md` (physics article, slug `the-connection-carrier-of-the-material-sector-why-the-action-is-one-sided`), `articles_physics/electroweak-theory-in-the-biquaternion-framework-the-u2-reach-and-the-chiral-wall.md`.

## 5. The Centre Bound and the Intrinsic Group

**The quantised central phase.**

$$
\boxed{\;L=\pi\,i\,m\,e_t+\pi\,n\,\vec U,\qquad m\equiv n\pmod 2\;}
$$

**The non-trivial claim.** The allowed central phases are quantised and their two labels are **locked mod $2$**: a half-turn in the centre and a half-turn in the representative direction must come together. The intrinsic group is therefore $(\mathrm{SU}(2)\times\mathrm{U}(1))/\mathbb{Z}_2$, and the kernel fixes which theta angles are available. This is the part's one dynamical-looking constraint that is genuinely the algebra's: it comes from the topology of $\mathrm{U}(2)$, not from an added assumption.

**Two readings, and the corpus chooses neither.** That the central extension is the *whole* extension, which makes hypercharge the central phase and weak isospin the module action; or that the central phase is the trace of a local structure the algebra does not contain. The article states both and says what the first cannot deliver: a central phase multiplies both values alike, so reading A cannot give two charges.

**Read on the representations, and checked against the table.** The lock is a statement about the group, so it can be turned round: a multiplet of spin $j$ carries an integer central charge $q$ only with $q\equiv 2j\pmod 2$, and the product group imposes no such parity. The framework's compact group is thus a $\mathbb{Z}_2$ quotient of the electroweak pair and not the pair, which is the group-level content of the dimension match $\mathfrak{u}(2)=\mathfrak{u}(1)\oplus\mathfrak{su}(2)$. Taken at the least integral step $q=6Y$, the seven rows of the hypercharge table all satisfy the lock, and on that table the lock is exactly the statement that electric charge is quantised in thirds — so the quotient is met by the observed content and is not a constraint that excludes it. It fixes parity and not scale: the values remain the anomaly solution, and the two couplings remain free, so the mixing angle stays a ratio of two free parameters.

**Source.** `articles_physics/the-extension-of-the-central-phase-the-centre-bounds-the-symmetry-group.md`, `articles_physics/the-electroweak-pair-in-the-biquaternion-framework-the-quotient-and-the-parity-lock.md`.

## 6. The Breaking: Potential, Masses, $\rho$

**The abelian mechanism, which works, and the non-abelian one, which does not.** The framework's scalar is $\tilde\Xi=\xi e_t\in\mathbb{B}_{C}$, central, and the connection coefficient is central too, so left and right multiplication agree and the covariant derivative stays on $e_t$:

$$
D_{\imath}\tilde{\Xi}\Big|_{\langle\tilde{\Xi}\rangle}=2\pi\,i\,ϙ\,A_{\imath}\,\langle\tilde{\Xi}\rangle,
\qquad
V(\xi^{*}\xi)=\beta\Bigl(\xi^{*}\xi-\frac{v^{2}}{2}\Bigr)^{2},\qquad |\xi|=\frac{v}{\sqrt2},
\qquad
\boxed{\;m_h^{2}=2\beta v^{2},\qquad M_A^2=\frac{(2\pi)^{2} ϙ^2v^2}{h^{2}}\;}
$$

**The non-trivial claim of the abelian case.** Three things make the derivation work and each is a trap avoided: the connection is central, so no ordering ambiguity arises; the mass comes from the **kinetic** term and not from the potential; and the would-be Goldstone is *eaten*, so the count $4-1=3$ is the massive vector. A central scalar cannot do the non-abelian case, because a central charge acts identically on both parts of a doublet-shaped object, and that is §2's scalar row stated dynamically.

**The doublet sector the part imports and computes.**

$$
V(\Xi_{\mathrm{Hig}})=-\mu^2\,\Xi_{\mathrm{Hig}}^{\dagger}\Xi_{\mathrm{Hig}}+\lambda\left(\Xi_{\mathrm{Hig}}^{\dagger}\Xi_{\mathrm{Hig}}\right)^2 ,
\qquad
M_W=\frac{g\,v}{2},\qquad M_Z=\frac{\sqrt{g^2+g_{\mathrm Y}^2}\,v}{2},\qquad M_\gamma=0,
$$

$$
\langle H\rangle=\frac{v}{\sqrt2}I_2
\qquad\text{and in the same sector}\qquad m_h^2=2\lambda v^2 .
$$

**The non-trivial claim.** The condensate proportional to the identity is what makes the breaking custodial: the potential depends only on $\mathrm{tr}(\Xi_{\mathrm{Hig}}^{\dagger}\Xi_{\mathrm{Hig}})$, so it has an $SU(2)_L\times SU(2)_R$ larger than the local one, and the vacuum breaks it to the diagonal $SU(2)_V$. The tree-level $\rho$ is then exactly one, and $M_{W^1}=M_{W^2}$ is the residual $\mathrm{U}(1)_{\mathrm{em}}$ and not an arithmetic accident.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Two checkable numbers.** The sector has five measured quantities and four tree-level relations, so one combination is a genuine test; it passes at tree level to the accuracy of the one-loop correction. Route A — measured $g$, $g_Y$, $v$ — gives $2.6220\times10^{-18}$ and $2.9901\times10^{-18}$ and is a consistency check on the relations, not a pure tree statement.

**One member without a block.** `the-higgs-mechanism-as-an-erasure-of-information-in-biquaternionic-form` reads the same breaking as a loss of information; it adds a reading and no equation, which is why the section's block stands on the potential and this article is listed.

**Source.** `articles_physics/the-higgs-mechanism-in-biquaternionic-form.md`, `articles_physics/electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.md`.

## 7. Custodial Symmetry and What It Organises

**The invariant form.**

$$
\rho=\frac{M_W^2}{M_Z^2\cos^2\theta_W},
\qquad
\tilde Q\longmapsto g_L\,\tilde Q\,g_R^{*},\qquad g_{L,R}\in\mathbb{H}^1_{\mathbb{B}},
$$

$$
\rho=\frac{\sum_iv_i^{2}\bigl[T_i(T_i+1)-T_{3i}^{2}\bigr]}{\sum_i2v_i^{2}T_{3i}^{2}} .
$$

**The non-trivial claim.** The custodial action is the algebra's **left–right multiplication**, so the framework supplies the action on the real-quaternion space rather than borrowing it: given a quaternion-valued scalar, the $SU(2)_L\times SU(2)_R$, its diagonal and its central-invariant vacuum are all present. And the custodial triplet and the pion triplet are the **same group with the same adjoint and the same normalisation** $2\,\mathrm{Sc}(T_aT_b)=\tfrac12\delta_{ab}$, which is why the electroweak $\rho$ and the chiral-lagrangian statements are one statement at two energy scales. A condensate with a different direction gives $\rho\neq1$ by the general formula.

**Source.** `articles_physics/custodial-symmetry-and-the-rho-parameter.md`.

## 8. The Precision Sector: Three Parameters, Three Numbers

**The count is the claim.**

$$
\boxed{\;8-2-3=3\;}
$$

$$
S=\frac{4s_W^2c_W^2}{\alpha}\left[\Pi'_{ZZ}(0)-\frac{c_W^2-s_W^2}{s_Wc_W}\Pi'_{Z\gamma}(0)-\Pi'_{\gamma\gamma}(0)\right],
$$

**The non-trivial claim.** Three and not more, because the vacuum polarisation has more freedom than the three inputs fix, and the freedom is three-dimensional: eight transverse components, less two from the photon's local invariance, less three from the three inputs. Each parameter measures one thing — $S$ the isospin-breaking slope, $T$ the custodial-breaking value (that is, $\rho$ written as a deviation), $U$ the custodial-breaking slope. The fit is over-determined: some twenty quantities against three parameters, which is why it can fail and why the fact that it does not is a test.

**The prediction.** The fit put the Higgs in a window, and it was found at $4.0845\times10^{-18}$ inside it. This is the one place in the sector where a precision fit predicted a mass before discovery, and the prediction assumed the Standard Model content, the oblique truncation and the measured top mass. It does not generalise: a new sector enters with three unknown parameters, so what the fit supplies there is a region in the $S$–$T$ plane.

**What the algebra contributes and does not.** It gives the *reason* three combinations survive; it does not give their values, which are set by the particle content, and the particle content is the row marked *no route yet*. Two of the three parameters were used earlier in the part — $\rho=1$ at tree level, and $\rho-1\approx\alpha T$ — and this article is where $T$ is finally defined.

**Source.** `articles_physics/electroweak-precision-observables-the-oblique-parameters-s-t-u.md`, `articles_physics/the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.md` (recorded: the one-loop potential and the Coleman–Weinberg mechanism are transcriptions).

## 9. Anomalies, the Measure and the Fujikawa Route

**Two routes, two explanations, one coefficient.** The diagrammatic route says *what* the anomaly is; the measure route says *why* it is unavoidable.

$$
\mathcal D\tilde\Xi\mapsto\mathcal D\tilde\Xi\,\exp\Bigl(i\int\alpha\,\mathcal A\Bigr),
\qquad
a(x)=-\frac{ϙ^2}{32\pi^2}\,\epsilon_{{\imath}{\jmath}\rho\sigma}F_{{\imath}{\jmath}}F_{\rho\sigma},
$$

$$
\tfrac14\sum_{{\imath},{\jmath},\rho,\sigma}\epsilon_{{\imath}{\jmath}\rho\sigma}F_{{\imath}{\jmath}}F_{\rho\sigma}
=\frac{2i}{c}\,I_2\quad(\text{Lorentzian}),\qquad I_2=\vec E\cdot\vec B .
$$

**The non-trivial claim.** The coefficient is **transcribed, not computed from an algebra trace**. The reason is structural and worth memorising: the four-index symbol needs four independent directions a trace can see, and in the algebra the product of four distinct units is $\pm e_t$ or $\pm\vec e_k$ and never a multiple of the pseudoscalar $\omega$, so the chirality-weighted trace is blind to it. What the algebra does supply is the *identity* of the insertion — the axial rotation is the pseudoscalar, and $\omega^2=-e_t$ is the statement that the orientation is a square root of minus the identity — and the null-cone structure, where the left action on the six bivector components has rank four and a two-dimensional kernel on the null cone with $f^2=0$ throughout ($5$ null wave vectors, residual below $2\times10^{-14}$).

**What cancellation does and does not do.** Anomaly cancellation constrains the hypercharges, the colours and the weak representations; it does **not** fix them uniquely, does not fix the normalisation, and says nothing about singlets. The corpus's own connection structure, being vector-like, is anomaly-free automatically — which is the same fact as §4's letter law seen from the other side. The coefficient is exact by Adler–Bardeen, and the modern reason is that the integrated anomaly is an index, an integer a continuous renormalisation cannot move.

**Source.** `articles_physics/anomalies-and-anomaly-cancellation.md`, `articles_physics/the-fujikawa-method-and-the-path-integral-anomaly-in-biquaternionic-form.md`.

## 10. The Neutrino: Conjugation, Majorana, Seesaw

$$
\boxed{\;\tilde\Xi^{c}=\mathcal C\tilde\Xi=i\,\bar{\tilde\Xi},\qquad \mathcal C^{2}\tilde\Xi=\tilde\Xi\;}
\qquad
\mathcal{C}(\tilde{\Xi})=\bar{\tilde{\Xi}}\,\vec e_z,\qquad \xi^{2}=1,
$$

$$
\boxed{\;m_\nu\simeq\frac{m_D^{2}}{M_R}\;}
$$

**The non-trivial claim.** The charge-conjugation operator squares to $+1$, so the Majorana condition is a **real** condition with real solutions, and the neutrino can be its own antiparticle. The choice of conjugation is forced and not free: among the three antilinear involutions and one linear one, the coefficient bar is the only conjugate-linear **automorphism**, hence the only one that commutes with left multiplication, and a real structure must commute with the action it defines. The mass is not the same object on the two routes: the Dirac mass is the linear pairing of the two values, the Majorana mass is the antilinear one, and the algebra supplies both carriers without choosing.

**The seesaw, stated as what the algebra does and does not do.** It distinguishes the two masses, supplies the carrier of each, and does not select the heavy scale, forbid or require a heavy singlet, or relate $m_D$ to the electroweak scale. The ratio is stable against radiative corrections — chiral symmetry keeps $m_D$ small, $M_R$ renormalises multiplicatively — so the smallness is not the fine-tuning the Higgs mass is. Below $M_R$ the whole effect is the dimension-five operator, and oscillation data fix the two differences and the angles but not the absolute scale.

**A trap.** The Majorana reality condition is *not* propagated as a flow: none of the sixteen unit-conjugated forms commutes with the equation, so the fixed space is not preserved, and a field equal to its conjugate at one time need not stay so.

**Source.** `articles_physics/the-neutrino-and-majorana-fermions-in-biquaternionic-form.md`, `articles_physics/the-majorana-equation-in-biquaternionic-form.md`, `articles_physics/the-seesaw-mechanism-and-majorana-mass-in-biquaternionic-form.md`.

## 11. Flavour: Masses as Invariants, Mixing as Misalignment

$$
M_f=\frac{v}{\sqrt2}Y^{f},\qquad M=WDV^{\dagger},\qquad D=\operatorname{diag}(m_1,m_2,m_3),
\qquad
\boxed{\;V_{\mathrm{CKM}}=W_u^{\dagger}W_d\;}
$$

$$
M_u=W_u\,D_u\,V_u^{\dagger},\qquad M_d=W_d\,D_d\,V_d^{\dagger},
\qquad
\mathcal{L}_{W}\supset\frac{g}{\sqrt2}W^+_{\imath}\sum_{a,b}V_{ab}\,\tilde\Xi_{\mathrm u,a}^{\dagger}\,i\bigl(i\,e_{\imath}\,\tilde\Xi_{\mathrm d,b,L}\,\vec e_{{\jmath}({\imath})}\bigr)\vec e_x+\text{h.c.}
$$

**The non-trivial claim.** Masses are the **singular values** of a mass matrix and mixing is the **misalignment of the left singular bases**; nothing else is physical. The decomposition is not a convenience: the kinetic terms are invariant under independent unitary rotations of each multiplet, so only a bi-unitary diagonalisation preserves them, and the singular-value decomposition is therefore forced. Thirteen is then a count: $54$ real parameters in the Yukawa sector, $41$ removed by flavour-basis freedom, thirteen left — nine masses, three angles, one phase. Each $3\times3$ complex matrix has exactly three bi-unitary invariants, which is *why* the nine masses are free.

**Why CP violation is where it is.** In this framework the connection interactions are generation-universal — the unit on the label times the algebra's generator — so mixing can only come from the mass operators, which multiply by a number on the label and leave the element alone and are not diagonal in the same basis. The invariant is the **commutator** of $H_u=M_uM_u^{\dagger}$ and $H_d=M_dM_d^{\dagger}$: if they commuted, the mixing would be a permutation of phases and there would be no CP violation. The Jarlskog determinant is the invariant of the two mass matrices, not of $V$ alone, and its smallness ($\lambda^6$) is a consequence of the hierarchy, not a tuned phase.

**The lepton sector is the same algebra with two new questions.** The PMNS matrix is $W_{\jmath}^{\dagger}W_e$; its four parameters are coordinates on $\mathrm{U}(3)/\mathrm{U}(1)^5$, of dimension $9-5=4$. The difference is that the neutrino masses are seven orders below the electron and the mixing is large instead of hierarchical. Meson mixing and the unitarity triangle are the closure test: five experimental techniques spanning tree and loop satisfy the unitarity relations of a $3\times3$ unitary matrix, and unitarity being a property of the group, the test has no adjustable content. GIM is also a framework-level statement: $VV^{\dagger}=1$ is the definition of a basis change on the label, so the constant term in the loop vanishes and the surviving term measures the non-centrality of the mass operator.

**What a derivation would need.** A scalar in the module rather than in the centre, so that it carries a non-central charge; a hypercharge assignment acting differently on the two chiralities; a potential and a Yukawa term invariant under both. The first is available, the second is §3's open item, the third is §2's.

**Source.** `articles_physics/the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.md`, `articles_physics/the-ckm-matrix-and-cp-violation-in-biquaternionic-form.md`, `articles_physics/the-pmns-matrix-and-lepton-mixing.md`, `articles_physics/meson-mixing-rare-decays-and-the-unitarity-triangle-as-a-closure-test.md`.

## 12. Choice of Representative: Why One Functional Does Two Jobs

$$
\mathcal{L}_{\mathrm{gf}}=-\frac{1}{2\zeta}\sum_{a=1,2}\Bigl(\sum_{\imath}\frac{\partial W^a_\mu}{\partial R_{\imath}}-\zeta M_W\,\xi^a\Bigr)^2-\frac{1}{2\zeta}\Bigl(\sum_{\imath}\frac{\partial Z_{\imath}}{\partial R_{\imath}}-\zeta M_Z\,\xi^0\Bigr)^2-\frac{1}{2\zeta_A}\Bigl(\sum_{\imath}\frac{\partial A_{\imath}}{\partial R_{\imath}}\Bigr)^2,
$$

$$
\mathcal{L}^{(2)}=\tfrac12\sum_{{\imath},{\jmath}}A_{\imath}\left[(\Pi-M^2)\delta_{{\imath}{\jmath}}+p_{\imath} p_{\jmath}\right]A_{\jmath},
\qquad
\boxed{\;Kv=0\;}
$$

**The non-trivial claim.** The quadratic part is not invertible because it is flat along the orbits; the chosen functional gives each would-be Goldstone a mass $\zeta M^2$ **and** cancels the derivative mixing between each Goldstone and the vector that ate it. Both jobs, one term — that is why the $R_\xi$ form is the one it is. The mass mixing matrix has a null vector, and the null vector is precisely the Goldstone direction. What the unitary representative hides — the Goldstones, and the manifest $\mathrm{SU}(2)$ — is restored, and the high-energy cancellation between the growing longitudinal propagator and the scalar exchange is the check on the whole sector. The Faddeev–Popov determinant and the ghost are in the machinery part of the category; the electroweak article states the row and its status.

**Source.** `articles_physics/fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.md`.

## 13. The Vector Bosons and the Neutral Current

$$
W_{{\imath}{\jmath} a}=\frac{\partial W_{{\jmath} a}}{\partial R_{\imath}}-\frac{\partial W_{{\imath} a}}{\partial R_{\jmath}}+g\sum_{b,c}\varepsilon_{abc}W_{{\imath} b}W_{{\jmath} c},
\qquad
Z_{\imath}=\cos\theta_W\,W_{{\imath} 3}-\sin\theta_W\,B_{\imath},\quad A_{\imath}=\sin\theta_W\,W_{{\imath} 3}+\cos\theta_W\,B_{\imath},\quad \tan\theta_W=\frac{g_{\mathrm Y}}{g},
$$

$$
\mathcal{L}_Z=\frac{g}{\cos\theta_W}\sum_{f,{\imath}}\varepsilon_{\imath} Z_{\imath}\bar f\gamma_{\imath}\Big[\big(T_{3f}-Q_f\sin^2\theta_W\big)P_L-Q_f\sin^2\theta_W\,P_R\Big]f .
$$

**The non-trivial claim.** Three things the algebra supplies and two it does not. Supplied: the carrier of the massive vector as an element of $\mathbb{B}_{\Xi_{\mathrm{Hig}}}$; the three polarisations and the Proca equation; the **charge eigenvalues $\pm1$ of the charged $W$, as the eigenvalues of the adjoint action of the Cartan generator** $\tfrac12\mathrm{ad}_{i\vec e_z}$ on $\vec e_x\pm i\vec e_y$; and the self-couplings, whose structure constants are the quaternion commutator's, read off rather than inserted. The cubic and quartic vertices are the adjoint action written as a vertex, and the **abelian factor does not self-couple** because the central direction has vanishing structure constants — the algebra's own statement of what "abelian" means. Not supplied: the $W$ mass (imported with the factor $\tfrac12$ that is the scalar's isospin) and the chiral coupling.

**The angle is not a third coupling.** It is the one angle by which the two neutral fields must be rotated so that the photon couples as pure electric charge; once so defined, the $Z$ coupling follows with no further freedom. The neutral-current Lagrangian in the two currents $J^3$ and $J^Y$ reduces to the bracket above, and the vector and axial couplings $v_f,a_f$ are read from it.

**Source.** `articles_physics/the-w-and-z-bosons-in-biquaternionic-form.md`, `articles_physics/the-weinberg-angle-and-the-three-neutral-states.md`.

## 14. The Process Level, the Alternative Mass Route, and the Two Fermion Asides

**The contact interaction, whose shape is exact and whose strength is not.**

$$
J^{+}_{\imath}=\tilde{\Xi}_{\mathrm u}^{\dagger}iR_{\vec e_x}\,\gamma_{\imath}(1-\gamma_5)\tilde{\Xi}_{\mathrm d},
\qquad
\mathcal{L}_{\mathrm{eff}}=-\frac{4G_{\mathrm F}}{\sqrt2}\sum_{\imath}\varepsilon_{\imath} J^{+}_{\imath} J^{-}_{\imath},\qquad \frac{G_{\mathrm F}}{\sqrt2}=\frac{g^2}{8M_W^2},
$$

$$
\Gamma(\mu\to e\nu_{\mathrm{neu},e}\bar\nu_{\mathrm{neu},\imath})=\frac{G_{\mathrm F}^2m_\mu^5}{192\pi^3},\qquad \tau_{\imath}=\frac{1}{\Gamma}=4.0572\times10^{37}.
$$

**The non-trivial claim.** The chiral vertex is **one basis operator**, its multipliers are named, and its nilpotency is a theorem; that shape is algebraic and exact. What is not algebraic is any reason for nature to have used that shape with that strength, or on the left half only. The shape is the framework's; the strength and the asymmetry are inputs. That sentence is the part's verdict in miniature.

**Stueckelberg, which the algebra does supply.**

$$
\boxed{\;\tilde A_{\Xi_{\mathrm{Hig}},\mathrm u}=\tilde A_{\Xi_{\mathrm{Hig}}}-\tilde\nabla_{\Xi_{\mathrm{Hig}}}\xi\;},\qquad
\tilde{A}_{\Xi_{\mathrm{Hig}},2}=\tilde{A}_{\Xi_{\mathrm{Hig}}}-\tilde\nabla_{\Xi_{\mathrm{Hig}}}\Gamma,\qquad \xi_2=\xi-\Gamma,\qquad \Gamma\in\mathbb{R}.
$$

**The non-trivial claim.** The invariant combination is exact — verified on test fields — because the Stueckelberg field is the central scalar $\xi e_t$ and the vector is the material connection, and both shift by the same $\Gamma$. So a massive abelian vector without a Higgs is available in the framework's own letters, as the alternative route.

**The EDM.** The electric dipole term is built from the **anti-Hermitian** part of the algebra, which is the structural statement the article makes: the CP-odd operator needs the anti-Hermitian slot, and the CP-even one does not. **The left–right fermions.** $\mathrm{Cl}(3)\cong\mathrm{Cl}(2)\oplus\mathrm{Cl}(2)\cong\mathbb{B}\oplus\mathbb{B}$ and $\mathrm{Cl}(7)\cong\mathrm{Cl}(6)\oplus\mathrm{Cl}(6)$ give the split-biquaternion and bioctonionic carriers; the doubling is bought explicitly and the article records what it does and does not buy.

**Source.** `articles_physics/the-weak-force-in-biquaternionic-form.md`, `articles_physics/the-stueckelberg-mechanism-in-biquaternionic-form.md`, `articles_physics/the-electric-dipole-moment-and-the-biquaternion-anti-hermitian-structure.md`, `articles_internal/left-right-symmetric-fermions-from-complex-split-biquaternions-and-bioctonions.md`.

## 15. The Ledger

**Four labels, and no promotion.** *Established*: the four-dimensional compact algebra and its $\mathrm{U}(2)$; the non-abelian machinery on the three letters; the letter law and the mass selection rule $\varkappa_L=\varkappa_R$; the quantised central phase with $m\equiv n \pmod 2$; the abelian Higgs mechanism; the Proca kinematics and the charge eigenvalues; the custodial action and $\rho=1$ at tree level; the anomaly's identity of insertion. *Carried or transcribed*: the anomaly coefficient, the Coleman–Weinberg potential, the oblique parameters, the $R_\xi$ Lagrangian, the QCD-side numbers used in §3, the five sector actions of §16 and their component-level Gauss constraints. *Imported*: the group, the hypercharge table, the chiral assignment, the doublet, $g$, $g_Y$, $\theta_W$, $v$, every mass and every mixing angle. *Open or refused*: the chiral non-abelian representation, the non-central scalar, the internal fixing principle, the origin of the hypercharge assignment.

**Three refusals, stated as results.** The part does not derive weak isospin: the $\mathrm{SU}(2)$ present acts vector-like, and $\mathbb{B}\cong M_2(\mathbb{C})$ containing $\mathrm{SU}(2)$ in its commutator algebra is a coincidence of algebra, not a derivation. It does not derive hypercharge: a central phase gives one charge, not six. It does not derive the scalar sector: the framework's scalar is central, and a central field cannot break $\mathrm{SU}(2)$.

**The one-line verdict.** The corpus reaches the sector's kinematics, its algebra, its self-couplings and its abelian scalar mechanism; it imports its group, its quantum numbers, its angle and its masses; and it records the difference rather than blurring it.

## 16. The Lagrangian Articles of This Category

**Why this block.** The sector's other articles state the group, the doublet, the potential, the currents and the masses. Five articles state the actions of which those are the parts, and they are the only place in the part where a mass comes from a variation rather than a quotation.

**The five.**

- *The Lagrangian and the Electroweak Theory* — the unbroken action and its broken phase in one display; four Gauss constraints; the count eight-plus-four to nine-plus-two-plus-one; $m_W=gv/2$ and $m_Z=\sqrt{g^{2}+g'{}^{2}}\,v/2$ as couplings times one vacuum value; $Q=T^{3}+Y$ as the surviving combination.
- *The Lagrangian and the Higgs Field* — the scalar action and its potential in one variable, whose minimum is a three-sphere; three flat directions carrying the hypercharge current, and the vectors that eat them inheriting it; $m_h^2=2\lambda v^2$ with $g_{hhh}=3m_h^2/v$ and $g_{hhhh}=3m_h^2/v^2$, so one measured number fixes three vertices (the file writes the quartic $\beta$).
- *The Lagrangian and the W and Z Bosons* — connection kinetic terms plus one covariant scalar term; the photon's masslessness as the zero eigenvalue of a rank-three mass matrix; $\rho=1$ as a consequence of the single doublet and not a second condition.
- *The Lagrangian and the Weak Force* — the Proca action plus $-\frac{g}{2\sqrt2}(W^{+}J^{+}+W^{-}J^{-})$; the contact $-\frac{G_F}{\sqrt2}J^{+}J^{-}$ with $G_F/\sqrt2=g^{2}/(8M_W^{2})$, an exact Gaussian elimination followed by a momentum expansion whose scale is $M_W$. The four-fermion theory therefore has no parameter of its own, and the $V-A$ structure is the algebra's chirality projection.
- *The Lagrangian and the Stueckelberg Mechanism* — $S=\int d^{4}r\,[\tfrac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)-\tfrac12\mu^{2}\langle\tilde A_{\Xi_{\mathrm{Hig}}}-\tilde\nabla_{\Xi_{\mathrm{Hig}}}\xi/\mu\rangle_\natural]$, invariant under $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\Lambda$ and $\xi\mapsto\xi+\mu\Lambda$; the invariant mass term exists because the field strength cannot see a gradient of a scalar; three modes in every representative, one scalar and no ghost; the mechanism adds a field and no parameter.

**The pairing, which is per article and not per part.** None of the five uses the non-abelian trace, and the reason each pairing is the one it is differs. The complex doublet pairs with the Hermitian norm, $\sum_{\imath}(D_{\imath}\Xi_{\mathrm{Hig}})^{\dagger}(D_{\imath}\Xi_{\mathrm{Hig}})$, real and non-negative term by term; the asymmetry with the real connection fields is a statement about representations and not about the pairing. The weak contact pairs the current with its own modulus, $J^{+}_{\imath} J^{-}_{\imath}=\lvert J^{+}_{\imath}\rvert^{2}$, so the contact action is real with a definite sign. The Stueckelberg action reduces with the scalar part of the field-strength square, $\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)$. A density built on $2\,\mathrm{Sc}$ alone would not be invariant under the non-abelian conjugation, which is why the representative action of the parent category needs the trace.

**What the block settles that the rest of the file states as given.** That $m_W/m_Z=\cos\theta_W$ and the photon's masslessness follow from the direction the doublet does not see, and are not independent inputs. That the three degrees of freedom the vectors gain are the three the scalars lose, so no count is broken by the breaking. That the quartic curvature, the cubic and the quartic Higgs vertices are one number, $m_h$ and $v$, read three times.

**What it declares absent, in its own words.** Fixing, ghosts, the $R_\xi$ charts, the Ward identities, the running of $g$ and $g'$, the oblique parameters and the precision observables. The category's $R_\xi$ article states those structures for the standard theory; it does not derive them from this action, and this family does not contain them. The actions themselves are written in the component dictionary, because the $\mathrm{U}(1)$ line is exact in the algebra and the $\mathrm{SU}(2)$ lines are only partly carried.

**Source.** `articles_physics/the-lagrangian-and-the-electroweak-theory.md`, `articles_physics/the-lagrangian-and-the-higgs-field.md`, `articles_physics/the-lagrangian-and-the-w-and-z-bosons.md`, `articles_physics/the-lagrangian-and-the-weak-force.md`, `articles_physics/the-lagrangian-and-the-stueckelberg-mechanism.md`.

## Summary

**What the part refuses.** Weak isospin as an internal group; hypercharge from the algebra; a chiral scalar; a non-abelian matter representation. Each is refused by a theorem, and each refusal is a result.

**The part in six formulas.**

$$
\exp(\mathbb B_{\Xi_{\mathrm{Hig}}})=\mathrm{U}(2),\qquad L=\pi\,i\,m\,e_t+\pi\,n\,\vec U,\ m\equiv n\pmod 2,\qquad \varkappa_L=\varkappa_R\ \text{(mass invariant)},
$$

$$
m_h^2=2\beta v^2,\qquad M_W=\frac{gv}{2},\qquad V_{\mathrm{CKM}}=W_u^{\dagger}W_d .
$$

**Five results to keep.** Representation is a function of spin, so the scalar cannot be a doublet, the fermion cannot be chiral and the vector matches. The letter law makes the framework's $\mathrm{U}(1)$ vector-like and the chiral mass term non-invariant. The central phase is quantised with the two labels locked mod $2$, which is the part's one dynamical constraint from the algebra. The abelian Higgs mechanism works and is the only one available, because the scalar is central. Masses are invariants and mixing is a misalignment; thirteen numbers is a count, not a list.

**The five actions, one verdict.** The action exists for the whole sector and for its four pieces, and every result in it is classical and exact: $m_W=gv/2$, $m_Z=\sqrt{g^{2}+g'{}^{2}}\,v/2$, $m_h^{2}=2\lambda v^{2}$ with $g_{hhh}=3m_h^{2}/v$, $G_F/\sqrt2=g^{2}/(8M_W^{2})$. What the variation never supplies is $v$, $\lambda$, the number of scalars, or any quantised structure.

**The five open items, in the corpus's own order.** Chiral non-abelian matter representation; hypercharge assignment; connection-charged scalar; internal fixing principle; the electroweak mixing angle. The first three are upstream: settling any one of them would not by itself produce the Standard Model.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\Xi_{\mathrm{Hig}}}$ | material sector, $\mathbb{R}(ie_t)\oplus\mathrm{SU}(2)$ |
| $\tilde A_{\Xi_{\mathrm{Hig}}}$, $A_{\imath}$ | connection, its $\mathrm{SU}(2)$ part |
| $\xi$, $\tilde\Xi$ | chirality basis operator; the fermion element |
| $\varkappa_L$, $\varkappa_R$ | the two values of the letter |
| $Y_Q,Y_u,Y_d,Y_L,Y_e$ | hypercharges of the five multiplets |
| $\theta_W$, $s_W$, $c_W$ | Weinberg angle and its sine and cosine |
| $\rho$ | $M_W^2/(M_Z^2\cos^2\theta_W)$ |
| $\beta$, $\lambda$ | the quartic coupling, written $\beta$ in the summaries and $\lambda$ in the action articles |
| $\zeta$ | $R_\xi$ representative parameter |
| $S$, $T$, $U$ | oblique parameters |
| $W_{u,d}$, $W_{e,{\jmath}}$ | diagonalising unitaries |

## Further Reading

Core: `representation-is-a-function-of-spin`, `chiral-fermions-in-the-biquaternion-framework`, `the-extension-of-the-central-phase-the-centre-bounds-the-symmetry-group`, `electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses`. Actions: `the-lagrangian-and-the-electroweak-theory`, then `the-lagrangian-and-the-higgs-field`, `the-lagrangian-and-the-w-and-z-bosons`, `the-lagrangian-and-the-weak-force`, `the-lagrangian-and-the-stueckelberg-mechanism`. Traps: `the-standard-model-as-the-low-energy-phase` (the three grades), `the-electroweak-symmetry-group-and-the-hypercharge-assignment` (the mixed-writing sign error, the third ray excluded by measurement), `the-majorana-equation-in-biquaternionic-form` (the reality condition not propagated). For the outer boundary of the whole category: `internal-summary-physics-of-the-vacuum-restructuring`.
