# __Audit: Does Each Category Have Its Own Lagrangian?__

*Status of this file.* A review, not an edit of any article, menu, plan or build file: only this audit is changed. **Rewritten around one formula: every Lagrangian is $\mathcal{L}_{\mathrm{gauge}}+\mathcal{L}_{\mathrm{matter}}+\mathcal{L}_{\mathrm{coupling}}$, and every table in §6 writes those three pieces out for every line.** "Without the coupling" therefore has one meaning — delete the third piece — and the mass columns sit beside them because a mass is not a coupling term. The argument is stated in words before any table** (§*The short answer, in words*); the tables are the evidence for it. The four forces and the charts have different carriers, different groups and different mass objects, and one flat ledger of thirty-seven rows hid that; the categories are now separated, and the cross-cutting definitions they share are stated once before them.

## 1. The question, and the only two answers

**In this category, at this spin, does a genuine action exist in the theory?** One question. Whether the corpus has printed it, which article holds it, and which menu heading it sits under are not part of the question.

| answer | meaning |
|---|---|
| **yes** | there is a field of this spin in this category, and a functional on it whose variation is that field's equation |
| **no** | there is not, and a reason is named |

**"Spin" means one of the corpus's three carriers**: spin $0$ is the line $\mathbb{R}e_t$, spin $\tfrac12$ the plane $\Sigma(\vec u)$, spin $1$ the vector part $\mathfrak{k}$ — dimensions $1$, $2$, $3$. **It does not mean "any field of that Lorentz spin".** A colour-triplet scalar is an ordinary field with a perfectly good Lagrangian and is not a carrier here; the same holds for the Rarita–Schwinger field of spin $\tfrac32$ and for Fronsdal and Vasiliev fields. **A "no" row is a statement about the roster and never about field theory at large.**

**The verdict.** Every category has a Lagrangian at every spin that has a carrier. **Thirty-seven lines, thirty-four occupied, three empty**, and all three empty lines fail for a reason outside the category proper: one has no carrier in the roster, one has no biquaternionic density, one has no commuting classical limit. **No category is without a Lagrangian.**

### 1.1 The answer in one paragraph

**Every Lagrangian in this audit is three pieces: the connection alone, the free carrier, and the term that needs both.**

$$
\mathcal{L}=\underbrace{\mathcal{L}_{\mathrm{gauge}}}_{\text{connection alone}}+\underbrace{\mathcal{L}_{\mathrm{matter}}}_{\text{free carrier}}+\underbrace{\mathcal{L}_{\mathrm{coupling}}}_{\text{connection}\times\text{current}}
$$

**"Without the coupling" means deleting the third piece and nothing else** — and what survives is a self-interacting gauge field plus a free, still-massive carrier, which is why that phrase caused so much trouble (§4). **No line here is unchanged by its coupling.** What the coupling generally does *not* do is create a mass: mass lives in the first two pieces, and only two mechanisms move it into the third — a vev multiplying $g^{2}A^{2}\lvert\digamma_{\mathrm{scf}}\rvert^{2}$, and a vev multiplying a Yukawa.

## 2. Lagrangian, action, equation: one formula, used three ways

**A Lagrangian is a density; an action is that density added up.**

$$
S[\digamma_{\mathrm{scf}}]=\int_{\Omega}\mathrm{d}^{4}x\;\mathcal{L}\bigl(\digamma_{\mathrm{scf}},\partial\digamma_{\mathrm{scf}}\bigr)
$$

| what you do | what you call the result |
|---|---|
| write it down at a point | the **Lagrangian**, $\mathcal{L}$ |
| integrate it over a region | the **action**, $S$ |
| vary the action and set $\delta S=0$ | the **equation of motion** |

**So "does a Lagrangian exist here" and "does an action exist here" is one question asked twice.** Every density in this corpus is local, a local density can always be integrated, and a functional that is an integral of a local density hands its integrand back. The two words are interchangeable in this audit, and the tables write the **density** — the object at a point — with the action being its integral.

**The relation that can genuinely fail is the next one, and it is not this one.** From a Lagrangian you may ask for canonical momenta and a Hamiltonian; Maxwell's Hessian is degenerate, so the Maxwell line has a Lagrangian and no Hamiltonian and pays with a constraint and the Lorenz condition. **Lagrangian without Hamiltonian is ordinary; Hamiltonian without Lagrangian is not.** Nothing here is of the second kind.

**Where an action can exist with no Lagrangian — not a case here.** A functional that is not the integral of any local density has no integrand to point at: a one-loop effective action carrying $\operatorname{Tr}\log$, Hamilton's principal function, an action defined only as a lattice limit. No line of this ledger is of that kind.

**And one case where both fail together.** Helmholtz's condition is asked of the *equation* and decides whether any density has it as its variation (`physics.md:487`). A non-variational equation has neither a Lagrangian nor an action — the viscous term, and the only entry in the audit where the failure is of this kind.

## 3. The verdict at a glance

| category | the group | $\dim$ | rank | lines | yes | no | $\mathcal{L}_{\mathrm{coupling}}$ sits | the mass object |
|---|---|---|---|---|---|---|---|---|
| Action | any $G$ | — | — | 1 | 1 | 0 | nowhere — no matter field is named | none |
| Force-Free | $\mathrm{SU}(1)$ | $0$ | $0$ | 3 | 3 | 0 | nowhere — nothing gauged | Proca $\nu_m^2$; Dirac $\nu_m$; KG $\nu_m^2$ |
| Primordial | $\mathrm{SU}(4)$ | $15$ | $3$ | 3 | 3 | 0 | on the two matter rows | scalar $\mu^2>0$ only |
| Strong | $\mathrm{SU}(3)$ | $8$ | $2$ | 3 | 3 | 0 | on the two matter rows | $m_f$; pion and axion derived |
| Electroweak | $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | $4$ | $2$ | 3 | 3 | 0 | on all three lines | $-\mu^2<0$; $v^2g^2/8$ on $W^2$ |
| Standard Model Assembly | $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$ | $12$ | $4$ | 3 | 3 | 0 | on all three lines | $-\mu^2$ block repeated |
| Electromagnetism | $\mathrm{U}(1)_{\mathrm{em}}$ | $1$ | $1$ | 3 | 3 | 0 | on the matter rows; **not on the photon** | $\nu_m$ on matter only |
| Relativistic Quantum Theory | $\mathrm{U}(1)_{\mathrm{em}}$ / $\mathrm{SU}(1)$ | $1/0$ | $1/0$ | 3 | 3 | 0 | on all three lines | $\nu_m^2$; $\nu_m$; $\tfrac1m$ |
| Non-Relativistic Quantum Theory | $\mathrm{U}(1)_{\mathrm{em}}$ / $\mathrm{SU}(1)$ | $1/0$ | $1/0$ | 3 | 3 | 0 | scalar and spinor; **not on the vector** | $\tfrac{1}{\nu_m}$ inverted |
| Relativistic Non-Quantum | $\mathrm{SU}(1)$, $\mathrm{U}(1)_{\mathrm{em}}$ on the coupled line | $0/1$ | $0/1$ | 3 | 3 | 0 | vector and scalar; **not on the spinor** | $mc^2\varrho^2$ |
| Non-Relativistic Non-Quantum | $\mathrm{SU}(1)$ | $0$ | $0$ | 3 | 2 | 1 | nowhere — no connection | $\tfrac{1}{2m}$ |
| Gravity | $\mathrm{Diff}(M)$ | $\infty$ | — | 4 | 4 | 0 | on the matter rows | $m$; $m^2$; $\Lambda$ is not one |
| roster | — | — | — | 2 | 0 | 2 | — | — |
| **total** | — | — | — | **37** | **34** | **3** | **22 rows; 2 on a neighbour row; 13 nothing to couple** | — |

**Four features of that table are the audit's substance.** The four force categories form one nested chain, $\mathrm{SU}(1)\subset\mathrm{SU}(2)\subset\mathrm{SU}(3)\subset\mathrm{SU}(4)$, counted $0,3,8,15$, with the electroweak rung off it at four. **A mass appears on a connection in exactly one row** — the electroweak vector — and there it is a scalar's number written in $v$. **Every other vector line is `no`** in both mass columns, which is what those columns exist to show. **Nine of the thirty-five category lines carry no coupled functional** — six in the categories where nothing is gauged, plus the non-relativistic-quantum vector, the relativistic-non-quantum spinor, and the gravity spin-$2$ line, whose couplings are carried by the three lines below it — and none of those nine is an empty line, since the `exists` column is judged on the uncoupled functional. And **the three empty lines sit outside the categories proper**: one in the classical limit, two in the roster.

### 3.1 The four groups

| rung | category | the group | $\dim$ | rank | source |
|---|---|---|---|---|---|
| $4$ | Primordial | $\mathrm{SU}(4)$ | $15$ | $3$ | `articles_physics/the-symmetry-group-su4-of-the-primordial-model.md:92` |
| $3$ | Strong | $\mathrm{SU}(3)=\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb{C}e_t)$ | $8$ | $2$ | `articles_physics/the-symmetry-group-su3-of-the-strong-force.md:77` |
| $2$ | Electroweak | $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | $4=3+1$ | $2=1+1$ | `articles_physics/the-symmetry-group-su2l-times-u1y-of-the-electroweak-force.md:8` |
| $1$ | Force-Free | $\mathrm{SU}(1)=\{e\}$ | $0$ | $0$ | `articles_physics/the-symmetry-group-su1-of-the-force-free-case.md:123` |

**The extra electroweak generator is the hypercharge factor**, which is an index on the condensate rather than a member of the chain: the strong rung is the stabiliser of the line, and the weak factors arrive as the index that breaks the rung above rather than as debris of it. **The algebra's own compact group is $\mathrm{U}(2)=(\mathrm{SU}(2)\times\mathrm{U}(1))/\mathbb{Z}_2$** — the same algebra and dimension, a *different group*, since the quotient identifies $(-1,-1)$ with the identity and the product does not (`articles_physics/the-electroweak-pair-in-the-biquaternion-framework-the-quotient-and-the-parity-lock.md:35`). Both statements are needed and neither replaces the other.

### 3.2 Three $\mathrm{U}(1)$s, and they are not the same group

| the $\mathrm{U}(1)$ | what it is | where it appears |
|---|---|---|
| the centre | the algebra's central phase, $\tilde\Xi\mapsto e^{i\theta_{\mathrm{cen}}}\tilde\Xi$; the reason a charge can be defined at all | every coupled line, and the $\mathrm{U}(1)$ inside $\mathrm{U}(2)$ |
| $\mathrm{U}(1)_Y$ | hypercharge, the abelian factor of the product | the electroweak and Standard Model lines only |
| $\mathrm{U}(1)_{\mathrm{em}}$ | the unbroken mixture, generated by $Q=T_{3L}+\tfrac12Y$ | the electromagnetism lines, and every coupled line below them |

**The corpus builds the coupling not by postulating $\mathrm{U}(1)$ but by localising the central phase**: $\tilde\nabla_{\Phi}+\frac{2\pi i\,ϙ}{h}\tilde A_\Phi$, with $ϙ$ a parameter of the field and $ϙ=-e$ for the electron (`articles_physics/the-coupled-dirac-equation-in-biquaternionic-form.md:17`, `:83`). So the $\mathrm{U}(1)_{\mathrm{em}}$ of the coupled lines is **the centre's phase, localised**, with the electric charge as its parameter — not hypercharge. The three share one algebra, one generator and one dimension, and no two are interchangeable.

## 4. The three pieces

**One formula, and every table in §6 is a row of it.** The split is not decoration: it is the only way to say what a coupling does without the sentence collapsing into "it depends".

| the piece | what it is | what it contains | what it depends on |
|---|---|---|---|
| $\mathcal{L}_{\mathrm{gauge}}$ | the connection's own functional | $-\tfrac14F^{2}$, the gauge fixing, the ghosts; **and the commutator**, if the group is non-abelian | the group — no matter field |
| $\mathcal{L}_{\mathrm{matter}}$ | the free carrier | kinetic terms with $\partial_{\imath}$, **and whatever mass a free field of that carrier may carry** | the carrier — no connection |
| $\mathcal{L}_{\mathrm{coupling}}$ | the interaction | $gA_{\imath}j_{\imath}$, $g^{2}A^{2}\lvert\digamma_{\mathrm{scf}}\rvert^{2}$, and — with no connection at all — the Yukawa | both |

### 4.1 "Without the coupling" means: delete the third piece

**And what survives depends on which piece you are looking at.** That is the whole of the confusion, and it dissolves once the three are separated:

| the piece | survives? | so the coupling-off theory is |
|---|---|---|
| the connection | **yes, entirely** — including the commutator if the group is non-abelian | pure Yang–Mills: **self-interacting**, not a free photon |
| the carrier | **yes, entirely** — including its mass | a free massive field, which is a perfectly good theory |
| the interaction | **no** — this is the piece deleted | nothing left of it |

**Three consequences, and they are the audit's answer to its own earlier mistakes.**

1. **The coupling always changes the Lagrangian.** Deleting the third piece removes real terms on every line where it is not empty. No row in §6 shows a density that the coupling leaves alone.
2. **The coupling is not a choice to be made per line.** Once the group and the carrier are fixed, the third piece is fixed with them: the carrier says *which* generator acts, the group says whether there is one $g$ for all representations or a charge per field. The one genuine variable is whether the group is **gauged** — local, needing a connection — or left **global**, which needs none.
3. **The mass lives in the first two pieces.** This is the fact that wrecked the earlier column designs: a mass term is not a coupling term. Nearly every mass in this corpus is written with the connection switched off, and the two exceptions are vev effects.

### 4.2 Where a mass can sit, in the three-piece language

**A mass term is the only term with no derivative**, so it must pair the field with something. *What* it pairs with fixes both the power of mass and which piece the term belongs to:

| the mass | the piece | what allows or forbids it | the lines |
|---|---|---|---|
| $m^{2}A_{\imath}A_{\imath}$ on the connection | $\mathcal{L}_{\mathrm{gauge}}$ | **gauge invariance forbids it whenever the group is larger than $\{e\}$**; nothing forbids it when there is no gauge symmetry | Force-Free Proca only |
| $\bar\digamma_{\mathrm{fer}}\digamma_{\mathrm{fer}}$, $\lvert\digamma_{\mathrm{scf}}\rvert^{2}$, $\Xi^{*}\Xi$ — the field with its own conjugate or its chiral partner | $\mathcal{L}_{\mathrm{matter}}$ | the representation: **allowed if real, forbidden if chiral** | electromagnetism, quark, gravity, every free row |
| $\bar\digamma_{\mathrm{fer}}\digamma_{\mathrm{scf}}\digamma_{\mathrm{fer}}$ — two fermions and a scalar | $\mathcal{L}_{\mathrm{matter}}$ (a bare $\mu^{2}$) **and** $\mathcal{L}_{\mathrm{coupling}}$ (the Yukawa) | allowed, but the value arrives only at a vev | primordial, electroweak, Standard Model |
| $g^{2}A^{2}\lvert\digamma_{\mathrm{scf}}\rvert^{2}$ — the connection squared against a scalar | $\mathcal{L}_{\mathrm{coupling}}$ | allowed; it becomes $\tfrac{v^{2}}{8}g^{2}A^{2}$ at a vev | electroweak $W$ and $Z$ |

**So there are several masses, and they are not interchangeable.** Four distinct things carry the name:

| the sense | what it is | example |
|---|---|---|
| **a coefficient of mass dimension** | the number in front of a term; $[\mathcal{L}]=4$ fixes the power | $\nu_{m}$ ($[\nu_{m}]=1$), $\mu^{2}$ ($[\mu^{2}]=2$), $\Lambda$ ($[\Lambda]=4$) |
| **a term with no derivatives** | the structural definition — it must pair the field with something | $A^{2}$, $\lvert\digamma_{\mathrm{scf}}\rvert^{2}$, $\bar\digamma_{\mathrm{fer}}\digamma_{\mathrm{fer}}$ |
| **the physical mass** | the number a measurement returns, computed from the density | $M_{W}=\tfrac{gv}{2}$, $m_{h}=\sqrt2\lvert\mu\rvert$, $m_{\pi}^{2}=2B_{0}\mathcal M$ |
| **not a mass** | things with the shape of one | $\Lambda$ (an energy density), $\xi R\digamma_{\mathrm{scf}}^{2}$ (a coupling), $\tfrac{1}{\nu_{m}}$ (an inverse mass in a normalisation), $\vec S\cdot\vec B$ (a spin coupling) |

**Both tables in §4.2 say the same thing from two sides**, and that is the answer to "is the mass forced?": on a connection, gauge invariance forbids it except where there is no gauge symmetry; on matter, the representation allows or forbids it, and when it allows, **the value is a free parameter the category cannot explain**.

### 4.3 The two mass columns, and the one-line diagnostic

**Each row carries two mass columns because the answer changes when the third piece is added, and it changes in only three ways:**

| if the two cells | the mass is | where |
|---|---|---|
| **agree** — "the same", same symbol | a **parameter** the category cannot explain | electromagnetism, the quark, every free row |
| **differ**, "yes" only on the right | **written by the coupling**, through a vev | $W$, $Z$, every Yukawa mass, the pion |
| **differ** by "re-described" | the **same number**, a different object or symmetry | the Higgs radial mode $m_{h}^{2}=2\mu^{2}$ with the Goldstones eaten; the chart Proca $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$ |

**The diagnostic is one line: if the two mass cells agree, the mass is a parameter; if they differ, the coupling is its author.** That is the whole content of the second pair of columns — one column can record a number but cannot say who wrote it.

## 5. Why a line is empty

**Six conditions, and a line falls when one fails.** A genuine action needs a carrier of the spin; a representation of the group of that carrier's dimension and reality type; an invariant of the required dimension; a density built from the algebra's own elements; an integrable density (Helmholtz); and, for a classical or non-quantum line, a classical limit to take.

| condition | what fails | the lines |
|---|---|---|
| a carrier | there is no carrier of that spin in this roster | $\geq\tfrac52$ |
| a density in the algebra's own elements | the field is imported and the object that writes its invariant is not built | $\tfrac32$ |
| the group's representation | no representation of that dimension, so no field | none |
| invariance | the field exists and the term is forbidden | no line — three *terms* are forbidden |
| Helmholtz | no density has that term as its Euler–Lagrange expression | no line — the viscous term only |
| a classical limit | an anticommuting field has no real-valued one | NRNQ $\tfrac12$ |

**Three of the six empty the term and not the line, and that distinction is the whole audit.** The strong spin-$0$ line declines a *fundamental coloured scalar* and still carries four actions. The primordial spin-$1$ line forbids its mass and still carries the action. The NRNQ spin-$1$ line forbids viscosity and still carries the classical fluid functional. **A declined term is not an empty line.**

## 6. The categories, one section at a time

**Ordered as the corpus orders them.** Each section states the group, the carrier situation and the table for that category alone. The tables carry the same nine columns; the category is the heading rather than a column, since it would otherwise repeat thirty-seven times.

**Every row is one carrier in one category, split three ways.** *$\mathcal{L}_{\mathrm{gauge}}$* is the connection's density with no matter in it; *$\mathcal{L}_{\mathrm{matter}}$* is the carrier's density with $\partial_{\imath}$ everywhere and its own mass; *$\mathcal{L}_{\mathrm{coupling}}$* is what needs both. **A `—` in the first column on a matter row is not an omission**: the gauge piece of that sector is the vector row of the same section, and the cell says so.

**Three reasons a $\mathcal{L}_{\mathrm{coupling}}$ cell is empty, and they are different statements.** *Nothing is gauged* — $\mathrm{SU}(1)=\{e\}$ has no generator (§6.2, §6.9 vector, §6.11). *Nothing has a charge* — the carrier is uncharged but the group is not trivial; this happens only to the photon (§6.7 vector), because the photon **is** the connection. *The current is on another row* — the connection's own row cannot carry its own current (§6.3, §6.4 vector rows).

**The two mass columns then ask one question of the same row, twice:** what mass does the free density carry, and what mass is there once the third piece is in. They agree, differ by "yes", or differ by "re-described" — §4.3, and the three cases exhaust the ledger.

**Read one row at a time and the audit's claim becomes checkable in a single line.** Take the quark: a free massive fermion, plus one term $g_{s}\bar\Xi\gamma A t\Xi$. The coupling changed the Lagrangian and left the mass where it was. Take the $W$: a massless vector, plus $g^{2}A^{2}\lvert\digamma_{\mathrm{scf}}\rvert^{2}$, which at the vev **is** the mass. Same structure, different answer, and both visible without prose.

### 6.1 Action

**The group:** any $G$. **Lines: 1** (1 occupied, 0 empty). *The generic density, before any group is chosen.*

**Machinery, not a sector.** Yang–Mills is the density every non-abelian line below specialises, written before a group is chosen: it is form-invariant on a connection in any matrix algebra, which is why it fixes no representation and no matter content. **The category's remaining articles are arrows** — from a density to an equation, and from that equation to a commutator — and an arrow is not an integrand. The article whose title carries both "the Lagrangian" and "second quantisation" therefore contributes no row: it describes a promotion, and a promotion has neither a Lagrangian nor an action.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| any $G$ | $1$ | Yang–Mills | $-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ with the commutator inside $F$, $-\tfrac{1}{2\zeta}(\partial A)^{2}$ and ghosts — **this is the whole density on this line** | — (the spin-$1$ field here *is* the connection; no carrier is named) | — (nothing to couple it to: the currents appear in §6.3–§6.7) | **no** — a bare $m^{2}\operatorname{tr}(A_{\imath}A_{\imath})$ breaks the invariance | **no** — and none of the coupling terms is one: $[A_{\imath},A_{\jmath}]^{2}$ carries no mass | **yes** | **not specific to a group**: form-invariant on a connection in any matrix algebra, so it fixes no representation and no matter content |

### 6.2 Force-Free

**The group:** $\mathrm{SU}(1)=\{e\}$. $\dim=0$, rank $0$. **Lines: 3** (3 occupied, 0 empty). *No generator is gauged, so nothing is a connection.*

**No force means nothing is gauged.** $\mathrm{SU}(1)=\{e\}$ is not a small group; it is the absence of a group, and its consequences are exact: no generator, no connection, no field strength built from a shift, and no redundancy in the potential. What the category carries is a **medium**, not a potential — the Proca field read as $A_{\imath}=r\,u_{\imath}$, a density and a velocity (`articles_physics/the-lagrangian-and-the-spin-one-fluid.md:17`). The density is one field term and one mass term, with $\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)$ a pure vector (`articles_physics/the-lagrangian-and-the-proca-equation.md:12`).

**This is where an earlier version of this file was wrong, twice.** It listed the spin-$1$ line as "free Maxwell; free Proca" and described the two as differing by the mass term alone. Both are wrong here. **Maxwell is a gauge theory and belongs to Electromagnetism**; at $\nu_m\to0$ the Proca equation acquires the shift symmetry, loses a mode, and its potential becomes a connection — the object changes category rather than staying here at zero mass. The corpus says it in as many words: *"In the massless theory $S=0$ can be reached from any potential by a local transformation, so it is a choice of representative; here no local transformation exists"* (`articles_physics/the-lagrangian-and-the-proca-equation.md:115`), and *"No pure-gradient solution"* (`:248`).

**The mass is therefore not decoration on this line; it is the term that makes the field a field.** The polarisation count is the check: three for Proca, two for Maxwell (`articles_physics/the-proca-equation-massive-spin-1-in-biquaternionic-form.md:5`).

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{SU}(1)=\{e\}$ | $1$ | Free Proca | $\tfrac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)-\tfrac12 4\pi^{2}\nu_{m}^{2}\langle\tilde A_{\Phi}\rangle_{\natural}$ — **the mass is here, on the connection, and allowed because $\mathrm{SU}(1)=\{e\}$ has no invariance to break** | — (the vector is the connection) | — (nothing is gauged, so there is no third piece to write) | **yes** — $\nu_{m}^{2}\langle\tilde A_{\Phi}\rangle_{\natural}$, $[\nu_{m}^{2}]=2$ | **the same** — nothing is gauged, so nothing can change it | **yes** | **not a Maxwell line**: at $\nu_m\to0$ the shift $\tilde A_\Phi\mapsto\tilde A_\Phi+\tilde\nabla_\Phi\Lambda$ becomes a symmetry, the potential becomes a connection, one mode is removed and the object leaves this category for Electromagnetism; the mass term is what keeps three modes rather than two (`articles_physics/the-lagrangian-and-the-proca-equation.md:115`, `:248`) |
| $\mathrm{SU}(1)=\{e\}$ | $\tfrac12$ | Free Dirac | — (nothing is gauged on this line) | $\tfrac{hc}{4\pi}\mathrm{Re}\,\mathrm{Sc}\bigl[\tilde\Xi_{L}^{*}(\tilde\nabla_{\Phi})^{\natural}\tilde\Xi_{L}+\tilde\Xi_{R}^{*}\tilde\nabla_{\Phi}\tilde\Xi_{R}\bigr]-2\pi\nu_{m}(\tilde\Xi_{L}^{*}\tilde\Xi_{R}+\tilde\Xi_{R}^{*}\tilde\Xi_{L})$ — kinetic **and** the mass cross term, both free | — | **yes** — $\nu_{m}$ on the chiral pair, $[\nu_{m}]=1$ | **the same** | **yes** | **not second order**: first order, the mass a cross term joining the two chiral parts |
| $\mathrm{SU}(1)=\{e\}$ | $0$ | Free Klein–Gordon | — | $\mathrm{Sc}\bigl[\sum_{\imath}(\partial_{\imath}\tilde\Xi)^{*}\partial_{\imath}\tilde\Xi\bigr]-4\pi^{2}\nu_{m}^{2}\tilde\Xi^{*}\tilde\Xi$ — kinetic and mass, both free | — | **yes** — $\nu_{m}^{2}$, $[\nu_{m}^{2}]=2$ | **the same** | **yes** | **not first order in time**: second order, and the mass sits in the potential |

### 6.3 Primordial

**The group:** $\mathrm{SU}(4)$. $\dim=15$, rank $3$. **Lines: 3** (3 occupied, 0 empty). *The rung above the strong force; one coupling on fifteen generators.*

**One coupling, one connection, one scalar matrix.** The sector is $\mathrm{SU}(4)$ with a single $g_4$ in the representative, fermion and scalar kinetic terms, and the scalar is a Hermitian $4\times4$ matrix — sixteen real scalars — and not a quartet.

**Two structural facts decide the rows.** **No mass term is written for the connection**: a bare mass breaks the invariance the curvature term rests on. And **the sixteen Weyl fields carry no mass in $\mathcal{L}_\xi$**; the mass is in the Yukawa, and above the condensation the minimum is symmetric, $\langle\Xi\rangle=0$, so the group is exact and the fermions are massless. That is why the scalar is the matrix and not the quartet: $\mathbf{4}\otimes\mathbf{4}=\mathbf{6}\oplus\mathbf{10}$ has no $\bar{\mathbf{4}}$, so a quartet scalar could not give the sixteen a mass even after condensing.

**The scalar's own quadratic terms are a mass, and they break nothing.** $\mu_{\Xi}$ and $\mu_2^2$ are both **positive** — the corpus is explicit that the origin is the minimum and the group is exact (`articles_physics/the-lagrangian-and-the-primordial-model.md:121`). A mass term with the sign that does not condense.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{SU}(4)$ | $1$ | The $\mathrm{SU}(4)$ curvature term | $-\tfrac14\sum_{a=1}^{15}\sum_{\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ with $F=\partial A-\partial A-ig_{4}[A,A]$, plus fixing and ghosts | — (the connection is the carrier on this row) | — **on this row**: the two currents are on the rows below, and both need this connection | **no** | **no** — no power of $g_{4}$ produces one while $\langle\Xi\rangle=0$ | **yes** | **no explicit mass term**: a bare mass for a connection breaks the invariance, so any mass would have to come from a mechanism — Higgs or Stueckelberg — and none is in this display |
| $\mathrm{SU}(4)$ | $\tfrac12$ | The $\mathrm{SU}(4)$ sixteen Weyl fields | — (the $\mathrm{SU}(4)$ kinetic term is the row above) | $\sum_{f=1}^{16}\bar\xi_{f}\,i\gamma_{\imath}\partial_{\imath}\xi_{f}$ — free and **massless**: no invariant $\bar\xi\xi$ exists for this multiplet | $-g_{4}\sum_{f,a}\bar\xi_{f}\gamma_{\imath}A_{a,\imath}t_{a}\xi_{f}$ — one term, and it is the whole gauge interaction | **no** | **not from the gauge coupling**: $m_{f}=y\langle\Xi\rangle$ is the Yukawa contribution, and it vanishes above $M_{\mathrm{VR}}$ where $\langle\Xi\rangle=0$ | **yes** | **not a mass in the quartet reading**: $\mathbf4\otimes\mathbf4=\mathbf6\oplus\mathbf{10}$ has no $\bar{\mathbf4}$, so a quartet scalar would leave the sixteen massless — which is why the scalar is the matrix and not the quartet |
| $\mathrm{SU}(4)$ | $0$ | The Hermitian scalar matrix, four quartics | — | $\operatorname{tr}(\partial_{\imath}\Xi)^{\dagger}(\partial_{\imath}\Xi)-V(\Xi)$ with $V$ at $\mu_{\Xi}>0$ | $-2g_{4}\operatorname{tr}\bigl((\partial_{\imath}\Xi)^{\dagger}[A_{a,\imath}t_{a},\Xi]\bigr)+g_{4}^{2}\operatorname{tr}\bigl([A_{a,\imath}t_{a},\Xi]^{\dagger}[A_{b,\imath}t_{b},\Xi]\bigr)$ — and the second term would be a vector mass **if** $\langle\Xi\rangle\neq0$ | **yes** — $\mu_{\Xi},\mu_{s}$ on $\Xi^{2}$, both positive | **the same** — no quadratic term appears while $\langle\Xi\rangle=0$ | **yes** | **not a quartet Higgs**: the field is the whole matrix, so 16 real scalars |

### 6.4 Strong

**The group:** $\mathrm{SU}(3)=\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb{C}e_t)$. $\dim=8$, rank $2$. **Lines: 3** (3 occupied, 0 empty). *The stabiliser of the line inside $\mathrm{SU}(4)$.*

**One Lagrangian, three lines.** The rows are spins and the row-to-action map is not one-to-one: the gauge sector and the quark term are two terms of one QCD action, and the quark term cannot be written without $G_{a,\imath}$ because $D_{\imath}$ carries it.

$$
\mathcal{L}_{\mathrm{QCD}}
=-\tfrac14\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
+\sum_{f}\bar\Xi_{\mathrm{wfn},f}\Bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}-m_{f}\Bigr)\Xi_{\mathrm{wfn},f}
-\frac{1}{2\zeta}\sum_{a,\imath}\Bigl(\frac{\partial G_{a,\imath}}{\partial R_{\imath}}\Bigr)^{2}
+\sum_{a}\bar c_{a}\Bigl(-\frac{\partial^{2}}{\partial R_{\imath}\partial R_{\imath}}\Bigr)c_{a}
+\mathcal{L}_{cG}
$$

**In the action the gluon carries no mass and the quark carries one**, and the asymmetry is the sector's whole mass content: $m_f$ is a free parameter of the triplet, while a local bare gluon mass is forbidden by gauge invariance. **That is a statement about the density, not about the spectrum**: QCD confines, the physical states are colour singlets with a mass gap, and "massless in the action" must not be read as "a massless gluon propagates".

**The spin-$0$ line is not colour at all.** It holds four effective functionals — sigma, chiral pion, Skyrme, axion — and only the axion carries a colour coupling, through the **CP-odd** $G\tilde G$. **A CP-even scalar would couple through $GG$ instead, and no line here does that**; the two invariants are different operators and the corpus writes one of them. The pion action rests on the approximate $\mathrm{SU}(3)_L\times\mathrm{SU}(3)_R$ chiral symmetry of the light quarks, which is flavour and not colour, and that is why it is written on the unit quaternion $\tilde U$ with no colour index. **The axion is a colour singlet and sits in no colour multiplet**: naming $\mathrm{SU}(3)$ on its line records only that the operator carries the gluon field strength.

**Three tiers of claim are in this section, and the table cells must not be read as one.** Rows 1 and 2 are standard QCD in the corpus's letters. Row 3 is standard **effective field theory** — true as an expansion, not as a fundamental Lagrangian. The carrier statements are the corpus's own language and are true only inside it.

| the claim | its status |
|---|---|
| no local bare gluon mass; $m_f$ a free parameter | standard QCD |
| quarks in the $\mathbf3$, gluons in the $\mathbf8$ | standard QCD |
| the gauge and quark lines are one action | standard QCD |
| pion, Skyrme, axion describe the strong sector | **effective theory**, not fundamental |
| $m_\pi^2=2B_0\mathcal M$, $m_a^2=\Lambda^4/f_a^2$ | effective theory: derived, not put in |
| the spin-$0$ carrier is the one-dimensional line | **framework-specific** |
| "the same obstruction as the primordial vector" | framework-specific, and not checkable from QCD alone |

**The correction this section records.** An earlier version said $\mathrm{SU}(3)$ "declines a scalar", that nothing couples a scalar to a gluon, and that the strong force had three Lagrangians of $\mathrm{SU}(3)$ "depending on spin". Three separate falsehoods. **The Faddeev–Popov ghost $c_a$ in the QCD display is itself a spin-$0$ colour octet coupling to the gluon** through $\mathcal{L}_{cG}$; the axion is a colour singlet that couples through $G\tilde G$; and a coloured scalar — triplet, octet, squark, GUT scalar — is an ordinary field. What is true is narrower: **this corpus's spin-$0$ carrier is the one-dimensional line, whose $\mathrm{SU}(3)$ representation is the singlet, so no fundamental coloured scalar is a carrier here.** Colour and spin are independent.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{SU}(3)$ | $1$ | QCD, gauge sector: kinetic, fixing, ghosts | $-\tfrac14\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}-\tfrac{1}{2\zeta}\sum_{a,\imath}(\partial_{\imath}G_{a,\imath})^{2}+\mathcal{L}_{\mathrm{gh}}$, commutator inside $G$ | — (the connection is the carrier on this row) | — **on this row**: the quark current is the row below | **no** — none in the action | **no** — a gluon mass would break the invariance, and asymptotic freedom keeps the pole at zero | **yes** | **no explicit mass term** — gauge invariance forbids a local bare gluon mass, and that is standard QCD. **But it is not "a massless gluon exists"**: the spectrum confines and is gapped. **And the label is loose**: this line carries the fixing term and the ghost pair as well as the gluon kinetic term, so it is the gauge sector, not the gluon alone |
| $\mathrm{SU}(3)$ | $\tfrac12$ | QCD, quark term | — (the gluon kinetic term is the row above) | $\sum_{f}\bar\Xi_{f}\bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\partial_{\imath}-m_{f}\bigr)\Xi_{f}$ — free, and **$m_{f}$ is already there** | $-g_{s}\sum_{f}\bar\Xi_{f}\gamma_{\imath}A^{a}_{\imath}t_{a}\Xi_{f}$ — the entire strong interaction of quarks, in one term | **yes** — $m_{f}$, $[m_{f}]=1$, a parameter | **the same** — the coupling term carries no mass | **yes** | **not a separate Lagrangian** — the same action as the line above, and $D_{\imath}$ needs its gluon. **The colour assignment is the standard one**: quarks in the $\mathbf3$, gluons in the $\mathbf8$. What is peculiar to the corpus is the *module* it writes them on, the $3\times3$ block of $M_2(\mathbb{B})$, and not the representation |
| $\mathrm{SU}(3)$ through the axion $G\tilde G$; flavour $\mathrm{SU}(3)_L\times\mathrm{SU}(3)_R$ for the pion; nothing gauged otherwise | $0$ | Effective field theory: nonlinear sigma; chiral pion; Skyrme; axion | — | the sigma, pion, Skyrme and axion densities, written with $\partial$ | **nothing for the pion, the sigma or Skyrme** — colour singlets; for the axion $\tfrac{g_{s}^{2}}{32\pi^{2}}\tfrac{a}{f_{a}}G\tilde G$. The pion exists *because* colour breaks chiral symmetry and still carries no colour | **yes** — derived: $m_{\pi}^{2}=2B_{0}\mathcal M$, $m_{a}^{2}=\Lambda^{4}/f_{a}^{2}$ | **the same** — both follow from the breaking, and neither is a term of the third piece | **yes** | **not a fundamental QCD Lagrangian** — these are effective functionals, and the masses are derived: $m_\pi^2=2B_0\mathcal M$, $m_a^2=\Lambda^4/f_a^2$. **The axion is a colour singlet** and couples through the CP-odd $G\tilde G$; a CP-even scalar would couple through $GG$, which no line here does. **No fundamental coloured scalar in the Standard Model** — BSM scalars in $\mathbf3$ or $\mathbf8$ are ordinary fields, and their absence here is a fact about this roster |

### 6.5 Electroweak

**The group:** $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$. $\dim=4=3+1$, rank $2=1+1$. **Lines: 3** (3 occupied, 0 empty). *Off the chain: the extra generator is hypercharge, an index on the condensate.*

**Two groups share one algebra, and only one is written here.** The Standard Model's group is the product $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$: four generators, rank two. The algebra's own compact group is $\mathrm{U}(2)=(\mathrm{SU}(2)\times\mathrm{U}(1))/\mathbb{Z}_2$, of the same algebra, the same dimension and a **different group** — the quotient identifies $(-1,-1)$ with the identity and the product does not. The table writes the product, because the electroweak lines are the Standard Model's.

**The vector mass is the one place in this audit where a mass sits on a connection — and it is not a bare mass.** It arrives as $\tfrac{v^2}{8}g^2A_{\imath} A_{\imath}$ from $\lvert D\digamma_{\mathrm{scf}}\rvert^2$ at the vev, so $M_W=\tfrac{gv}{2}$ is a scalar's number written in $v$. **A Proca term written by hand would destroy the invariance; this term does not, because it is gauge invariant before the doublet is shifted.** The contrast with the primordial and strong vector lines — both `no` — is the mass column's content.

**The fermion mass is not in the density at all.** A chiral mass term $\bar\digamma_{\mathrm{fer}}\digamma_{\mathrm{fer}}$ is not invariant, so the matter line carries `no` and the mass arrives through $Y_{ab}\langle\omicron_{\mathrm{hgs}}\rangle$ after breaking.

**And the scalar's quadratic term has the sign that breaks.** $-\mu^2\lvert\digamma_{\mathrm{scf}}\rvert^2$ with $\mu^2>0$ — the mirror image of the primordial $\mu_{\Xi}>0$: same shape, opposite sign, opposite physics.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | $1$ | $W$ and $Z$ | $-\tfrac14\sum W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14\sum B_{\imath\jmath}B_{\imath\jmath}$ — massless, with the $\mathrm{SU}(2)$ commutator | — (the connection is the carrier on this row) | the two gauge currents of the rows below **and** $g^{2}A^{2}\omicron^{\dagger}\omicron$, which at the vev becomes $\tfrac{v^{2}}{8}\bigl[g^{2}(W_{1,\imath}W_{1,\imath}+W_{2,\imath}W_{2,\imath})+(gW_{3,\imath}-g_{\mathrm{Y}}B_{\imath})^{2}\bigr]$ | **no** — gauge invariance forbids a bare vector mass | **yes** — $\tfrac{v^{2}}{8}g^{2}$; it *is* the $g^{2}A^{2}$ term of the third piece, so $g=0$ makes it vanish | **yes** | **not a bare mass**: $M_W=gv/2$ comes from the scalar, and a gauge mass is forbidden before breaking |
| $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | $\tfrac12$ | Lepton and quark doublets | — | $\bar Q_{L}i\gamma_{\imath}\partial_{\imath}Q_{L}+\bar L_{L}i\gamma_{\imath}\partial_{\imath}L_{L}+\ldots$ — chiral and **massless** | the gauge currents $-g\bar Q\gamma W Q-g_{\mathrm{Y}}\bar Q\gamma B Q$ **and** the Yukawa $-\bar Q\omicron Y_{d}d-\ldots$, which is a different third piece acting on the same carriers | **no** — $\bar\digamma_{\mathrm{fer}}\digamma_{\mathrm{fer}}$ is not invariant | **yes, but from the Yukawa and not the gauge current**: $m_{f}=Y_{ab}v/\sqrt2$ after breaking | **yes** | **not a gauge-invariant Dirac mass**: mass appears only through the Yukawa coupling after breaking |
| $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | $0$ | Higgs | — | $(\partial_{\imath}\omicron)^{\dagger}\partial_{\imath}\omicron-\mu^{2}\omicron^{\dagger}\omicron-\varpi(\omicron^{\dagger}\omicron)^{2}$, $\mu^{2}<0$ — the mass is free and negative | the $gA$ cross term and $g^{2}A^{2}\omicron^{\dagger}\omicron$ — at the vev the second is the vector mass of the row above | **yes** — $-\mu^{2}$, $[\mu^{2}]=2$, negative | **re-described** — the same $-\mu^{2}$ becomes $m_{h}^{2}=2\mu^{2}$ for the radial field, and the three Goldstones are eaten | **yes** | **not a quartet**: one doublet, read in the radial and the physical chart |

### 6.6 Standard Model Assembly

**The group:** $\mathrm{SU}(3)\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$. $\dim=12=8+3+1$, rank $4$. **Lines: 3** (3 occupied, 0 empty). *The product, assembled from the rungs below it.*

**Not a new sector: the rungs side by side.** Three lines, and none adds a term — the vector line is the QCD and electroweak densities written together, the matter line is the Yukawa block, the scalar line is the electroweak Higgs block repeated.

**Why the assembly is not a transcription exercise.** Written out, the four sectors and the vacuum-angle term carry **sixty real parameters**, of which **nineteen** are physical and forty-one are removed by field redefinitions that change no physics (`articles_physics/the-standard-model-and-the-lagrangian-four-sectors-in-one-expression.md:20`). **Nothing in these three lines predicts a coupling**: the Yukawa matrices are inputs and no number follows for them.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{SU}(3)\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | $1$ | The vector sectors, combined | $-\tfrac14\sum(\partial G)^{2}-\tfrac14\sum(\partial W)^{2}-\tfrac14\sum(\partial B)^{2}$ with all three commutators, fixing and ghosts | — | the three currents and the $g^{2}A^{2}\omicron^{\dagger}\omicron$ of the doublet — one per factor, as in §6.4 and §6.5 | **no** | **yes on $W$ and $Z$ only** — the gluon receives none | **yes** | **not a new term**: the same QCD and electroweak densities side by side |
| $\mathrm{SU}(3)\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | $\tfrac12$ | Three generations, three Yukawa matrices | — | three generations with $\partial$ and no mass | three gauge currents and three Yukawa matrices | **no** | **yes** — $m_{f}=Y_{ab}v/\sqrt2$, all after breaking | **yes** | **not predicted couplings**: the matrices are inputs, and no number follows for them |
| $\mathrm{SU}(3)\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | $0$ | The Higgs term | — | $(\partial\omicron)^{\dagger}\partial\omicron-V(\omicron)$ | the $D_{\imath}$ of the product — the same block as §6.5, written once | **yes** — the same $-\mu^{2}$ | **re-described** — $m_{h}^{2}=2\mu^{2}$, one scalar and not three | **yes** | **not a second scalar**: the same block as the electroweak line |

### 6.7 Electromagnetism

**The group:** $\mathrm{U}(1)_{\mathrm{em}}$. $\dim=1$, rank $1$. **Lines: 3** (3 occupied, 0 empty). *The unbroken mixture $Q=T_{3L}+\tfrac12Y$.*

**A mass on the matter and never on the connection.** Maxwell's functional is one term, and the potential enters only inside $\tilde F$, which is what makes the shift a symmetry of the density. **A Proca mass would break exactly that**, which is why the spin-$1$ line is `no` and the photon mass is bounded by measurement rather than set by the action.

**The matter masses are free parameters here, and that is not an oversight.** A $\mathrm{U}(1)$ mass term $\bar\digamma_{\mathrm{fer}}\digamma_{\mathrm{fer}}$ is itself gauge invariant, so nothing forbids it — unlike the electroweak line, where the chiral structure makes the scalar mandatory. The electron mass is a number in the density, and its smallness has no explanation in this category.

**This is the category the first version of this audit declared empty at all three spins**, on the ground that no article under the heading is called a Lagrangian. That was filing mistaken for existence: $S=\int\tfrac{\epsilon}{2}\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)$ varies to $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$ (`articles_physics/the-lagrangian-and-the-electromagnetic-field.md:158`).

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{U}(1)_{\mathrm{em}}$ | $1$ | Maxwell | $-\tfrac14\sum_{\imath,\jmath}(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath})(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath})$ — abelian, so no commutator: **the density is already complete** | — (the connection is the carrier on this row) | — **for a second reason**: the photon is neutral, so $D_{\imath}=\partial_{\imath}$ on it and there is no current to multiply. §6.2 is empty because nothing is gauged; here something is gauged and the carrier is the connection itself | **no** | **no** — only a Proca term written by hand could, and that breaks the redundancy | **yes** | **no explicit mass term**: $S=\int\tfrac{\epsilon}{2}\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)$; a Proca mass breaks the gauge redundancy the functional rests on, and the photon mass is bounded by measurement |
| $\mathrm{U}(1)_{\mathrm{em}}$ | $\tfrac12$ | Dirac with minimal coupling | — | $\bar\digamma_{\mathrm{fer}}(i\gamma_{\imath}\partial_{\imath}-\nu_{m})\digamma_{\mathrm{fer}}$ — free, with $\nu_{m}$ | $-q\bar\digamma_{\mathrm{fer}}\gamma_{\imath}A_{\imath}\digamma_{\mathrm{fer}}$ — the current times the connection; the photon's own $-\tfrac14FF$ is the row above | **yes** — $\nu_{m}$, $[\nu_{m}]=1$ | **the same** — the coupling term carries a derivative | **yes** | **not a mass the gauge principle fixes**: a $\mathrm{U}(1)$ mass term $\bar\digamma_{\mathrm{fer}}\digamma_{\mathrm{fer}}$ is itself gauge invariant, so the electron mass is a free parameter here — unlike the electroweak line, where the scalar is required |
| $\mathrm{U}(1)_{\mathrm{em}}$ | $0$ | Charged scalar | — | $\sum_{\imath}(\partial_{\imath}\tilde\Xi)^{*}\partial_{\imath}\tilde\Xi-4\pi^{2}\nu_{m}^{2}\tilde\Xi^{*}\tilde\Xi$ | $-qA_{\imath}\bigl(\tilde\Xi^{*}\partial_{\imath}\tilde\Xi-(\partial_{\imath}\tilde\Xi)^{*}\tilde\Xi\bigr)+q^{2}A_{\imath}A_{\imath}\tilde\Xi^{*}\tilde\Xi$ | **yes** — $\nu_{m}^{2}$, $[\nu_{m}^{2}]=2$ | **the same** — $q^{2}A^{2}\tilde\Xi^{*}\tilde\Xi$ is a coupling of the scalar, not a mass for it | **yes** | **not uncharged**: two real components with a $\mathrm{U}(1)$ covariant derivative, which is what distinguishes it from free Klein–Gordon |

### 6.8 Relativistic Quantum Theory

**The group:** $\mathrm{U}(1)_{\mathrm{em}}$ on the coupled lines, $\mathrm{SU}(1)$ on the free ones. $\dim=1$ / $0$, rank $1$ / $0$. **Lines: 3** (3 occupied, 0 empty). *The chart where the quantum of action is present and relativity is exact.*

**The chart, not a force.** Every line here is an electromagnetic or force-free density read where the quantum of action is present and relativity is exact; the group is $\mathrm{U}(1)_{\mathrm{em}}$ on the coupled lines because the coupling is the electromagnetic one, and $\mathrm{SU}(1)$ on the free ones.

**The spin-$1$ line holds three different functionals, and they are not one functional at three couplings.** The *coupled Proca* carries a Proca mass and a covariant derivative; the *Maxwell* is the free one; the *topologically massive* is a $2+1$-dimensional theory — Maxwell plus a Chern–Simons term — whose mass has one derivative and no metric, so its variation is a total derivative and the equations stay invariant while the Lagrangian does not (`articles_physics/the-lagrangian-and-the-topologically-massive-connection.md:27`).

**The coupling adds two terms and neither is written out in the source.** Replacing $\tilde\nabla_\Phi$ by $\tilde\nabla_\Phi+\frac{2\pi i\,ϙ}{h}\tilde A_\Phi$ inside $\tilde F$ produces a linear term — current times connection — and a quadratic one, required for invariance. The mass term is *upgraded* rather than added: $\langle\tilde A_\Phi\rangle_\natural$ is not real on a complex carrier, so it becomes $\mathrm{Sc}(\tilde A^*\tilde A^\natural)$, which agrees with the free term on the material slice (`articles_physics/the-lagrangian-and-the-coupled-proca-equation.md:25`).

**What changes physically is the symmetry, not the mass.** On the complex carrier the mass term *keeps* the central phase, so a massive charged vector exists and a second Noether current appears: $j_{\imath}=\mathrm{Sc}(\tilde A^*i\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde A)$, the source the inhomogeneous Maxwell equation needs. In the free article the same term is what forbids that current, and the difference is the carrier's reality, not the coupling.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{U}(1)_{\mathrm{em}}$ | $1$ | Coupled Proca; Maxwell; topologically massive | the vector densities of this category: coupled Proca, Maxwell, and the topologically massive term — the Proca mass is on the connection, kept at the cost of a modified symmetry | — | $-qA_{\imath}j_{\imath}$ with a second current $j_{\imath}=\mathrm{Sc}\bigl(\tilde A^{*}i\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde A\bigr)$, which only the upgraded mass term permits | **yes** — $\nu_{m}^{2}$ | **the same value, a different symmetry** — it keeps the central phase, so a massive charged vector exists and a second current $j_{\imath}=\mathrm{Sc}(\tilde A^{*}i\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde A)$ appears | **yes** | **three different densities, not the free ones restated**: the *coupled Proca* has a Proca mass put in by hand and a source current $ϙ\tilde A$ in the derivative; the *Maxwell* is the free one, unchanged; the *topologically massive* is a **$2+1$-dimensional** theory — Maxwell plus a Chern–Simons term, no metric in the mass — so it is not a $3+1$-dimensional line at all. **All three are abelian: the group is $\mathrm{U}(1)_{\mathrm{em}}$, not the electroweak product, and the only term shared with the electroweak row is $-\tfrac14FF$. W and Z need a Higgs; this row's mass needs either a Proca term or a Chern–Simons one** |
| $\mathrm{U}(1)_{\mathrm{em}}$ | $\tfrac12$ | Coupled Dirac; QED | — | the free Dirac density of §6.2, with $\nu_{m}$ | $-q\bar\digamma_{\mathrm{fer}}\gamma_{\imath}A_{\imath}\digamma_{\mathrm{fer}}$ — QED | **yes** — $\nu_{m}$ | **the same** | **yes** | **not one half for a mass**: a massless chiral half is a legitimate charged field, and it is the mass term that pairs the two halves |
| $\mathrm{U}(1)_{\mathrm{em}}$ on the coupled line; $\mathrm{SU}(1)$ on the other two | $0$ | Interacting scalar; coupled Klein–Gordon; Goldstone | — | the free Klein–Gordon density of §6.2 | the covariant gradient and $q^{2}A^{2}\lvert\digamma_{\mathrm{scf}}\rvert^{2}$ — scalar QED | **yes** — $\nu_{m}^{2}$ | **the same**; the Goldstone carries none, every term being a derivative | **yes** | **not a potential for Goldstone**: every term carries a derivative, so no mass term can be written |

### 6.9 Non-Relativistic Quantum Theory

**The group:** $\mathrm{U}(1)_{\mathrm{em}}$ / $\mathrm{SU}(1)$. $\dim=1$ / $0$, rank $1$ / $0$. **Lines: 3** (3 occupied, 0 empty). *The Galilean chart with the quantum of action.*

**The Galilean chart.** The quantum of action is present and $c$ has been taken away, so the densities are first order in time and the mass appears **inverted**: the kinetic coefficient is $\tfrac{hc}{8\pi^2\nu_m}$, one over a mass. That is not a typographical oddity — it is what $2m$ becomes when the equation is written first order.

**The spin-$1$ line repeats the free-Proca density verbatim.** That is deliberate and it is the honest entry: the Proca functional is already the Galilean vector density at this rung, and no separate object exists to write. **A repeated functional is not a second Lagrangian**, and the row says so.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{U}(1)_{\mathrm{em}}$ on the coupled line; $\mathrm{SU}(1)$ on the free and classical ones | $0$ | Free Schrödinger; coupled; both classical rungs | — (nothing is gauged in the free rung) | $\mathrm{Sc}\bigl[\tfrac{ihc}{4\pi}\bigl(\tilde\Xi^{*}\partial_{r^{\prime}_{t}}\tilde\Xi-(\partial_{r^{\prime}_{t}}\tilde\Xi^{*})\tilde\Xi\bigr)-\tilde\Xi^{*}\tilde H_{\Psi}\tilde\Xi\bigr]$ | $-q\omicron_{\mathrm{pot}}\tilde\Xi^{*}\tilde\Xi$ and the mechanical gradient $\tilde\nabla^{\mathrm{mech}}_{\Phi}$ | **yes** — $\tfrac{1}{\nu_{m}}$ in the kinetic coefficient | **the same** — the coupling terms are a potential and a gradient, not a mass | **yes** | **not second order in time**: first order, which is why the momenta themselves are the constraints |
| $\mathrm{U}(1)_{\mathrm{em}}$ | $\tfrac12$ | Pauli | — | the free Pauli density, without $A$ | $qA_{t}$, the mechanical gradient, and $\tfrac{q}{m}\vec S\cdot\vec B$ — a spin coupling, not a mass | **yes** — $\tfrac{1}{\nu_{m}}$ | **the same** — $\vec S\cdot\vec B$ is a spin coupling | **yes** | **not relativistic**: no antiparticle, and the spin enters through a single $\sigma\cdot B$ term |
| $\mathrm{SU}(1)=\{e\}$ | $1$ | Galilean massive vector | $\tfrac12\sum_{\imath}\varepsilon_{\imath}(\partial_{\imath}\varrho)^{2}-\tfrac12 4\pi^{2}\nu_{m}^{2}\varrho^{2}$ — the Proca mass on the connection, as in §6.2 | — | — (Galilean, $\mathrm{SU}(1)$ gauges nothing; the coupled vector is §6.8) | **yes** — $\nu_{m}^{2}$ | **the same** | **yes** | **not four free polarisations**: the mass-shell constraint removes the timelike component and leaves three |

### 6.10 Relativistic Non-Quantum

**The group:** $\mathrm{SU}(1)=\{e\}$, with $\mathrm{U}(1)_{\mathrm{em}}$ on the coupled scalar line. $\dim=0$, rank $0$. **Lines: 3** (3 occupied, 0 empty). *The fluid reading: exact relativity, no quantum of action.*

**The fluid reading: exact relativity, no quantum of action.** These are the same fields in polar variables, and the mass changes character with the chart. In the spin-$\tfrac12$ line it is a **rest-energy density** $mc^2\varrho^2$; in the spin-$0$ line it is $\tfrac{1}{24}4\pi^2\nu_m^2\xi^2$ on the central scalar; in the coupled scalar it is absorbed into $V_{\Phi,\imath}=(\partial_{\imath} S_{\tilde\Xi}-qA_{\imath})/m$, where the mass sits in the denominator of a velocity.

**The spin-$1$ line is where the Proca mass becomes the density's own equation.** $\tfrac12(\partial_{\imath}\varrho)^2-\tfrac12 4\pi^2\nu_m^2\varrho^2$ is the mass-shell relation written as a functional of the magnitude alone — the same field, a different variable, and a mass that reads as a frequency rather than as a coupling.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{U}(1)_{\mathrm{em}}$ on the coupled line; $\mathrm{SU}(1)$ on the other | $1$ | Proca fluid; coupled Proca fluid | the Proca density in fluid variables, with $mc^{2}\varrho^{2}$ | — | $\kappa^{\mathrm{kin}}_{\imath}=\partial_{\imath}\theta_{\mathrm{pha}}+\tfrac{2\pi q}{h}A_{\imath}$ in place of $\partial_{\imath}\theta_{\mathrm{pha}}$ | **yes** — $\nu_{m}^{2}$, and $mc^{2}\varrho^{2}$ | **the same** | **yes** | **not a different field**: the same field in the fluid variables, where the mass-shell relation becomes the density's own equation |
| $\mathrm{SU}(1)=\{e\}$ | $\tfrac12$ | Dirac in $S_{\mathrm{op}}$; Dirac in $S_{\mathrm{box}}$ | — | $-\tfrac{h}{2\pi}c\rho_{\mathrm{num}}\partial_{r^{\prime}_{t}}\theta_{\mathrm{pha}}-\rho_{\mathrm{num}}V-mc^{2}\varrho^{2}$ | — (no connection on the spinor fluid line) | **yes** — $mc^{2}\varrho^{2}$, an energy density | **the same** | **yes** | **not the full gradient structure** in $S_{\mathrm{box}}$: it drops the gradients and with them part of the domain |
| $\mathrm{U}(1)_{\mathrm{em}}$ on the coupled line; $\mathrm{SU}(1)$ on the other two | $0$ | Central scalar; scalar fluid; coupled scalar fluid | — | $-\tfrac12\sum_{\imath}(\partial_{\imath}\xi)^{2}-\tfrac1{24}4\pi^{2}\nu_{m}^{2}\xi^{2}+g\rho\,\xi$ | $V_{\Phi,\imath}=(\partial_{\imath}S_{\tilde\Xi}-qA_{\imath})/m$ in place of $\partial_{\imath}S_{\tilde\Xi}/m$ | **yes** — $\nu_{m}^{2}\xi^{2}$ | **the same, moved into a denominator** — the mass now sits in $V_{\Phi,\imath}$ | **yes** | **not the complex field**: the central scalar is real, and the fluids drop the density gradient |

### 6.11 Non-Relativistic Non-Quantum

**The group:** $\mathrm{SU}(1)=\{e\}$. $\dim=0$, rank $0$. **Lines: 3** (2 occupied, 1 empty). *The classical limit: neither relativity nor the quantum of action.*

**The classical limit, and the one line that is empty because the limit does not exist.** Two of the three spins carry functionals — the Madelung form of the Schrödinger equation and a Clebsch-parametrised vector fluid — and both carry **no mass term**: what appears instead is $\tfrac{1}{2m}$ in the kinetic coefficient and $\mathcal{E}(\rho_{\mathrm{num}})$, an internal energy.

**The spin-$\tfrac12$ line is empty for a reason that is not about writing.** The carrier is anticommuting, so its classical limit is Grassmann-valued rather than real-valued: there is no commuting classical spinor field for a density to be a function of. The classical spin in this block is a **rotor variable, not a spinor field**, and a rotor is not this carrier.

**The line is not empty for lack of trying.** It fails on the classical-limit condition, one of the six in §5, and it is the only line in the audit that fails on that one.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{SU}(1)=\{e\}$ | $0$ | Classical Schrödinger, the Madelung form | — | $\mathcal{L}_{\mathrm{fl}}=-\rho_{\mathrm{num}}\bigl(\partial_{t^{\prime}}S+\tfrac{\sum_{\imath}\partial_{\imath}S\,\partial_{\imath}S}{2m}+V\bigr)$ | — (no connection at this rung) | **yes** — $\tfrac{1}{2m}$ | **the same** | **yes** | **not a viscous action**: Helmholtz, since the viscous term is no density's Euler–Lagrange expression |
| — | $\tfrac12$ | nothing | — | — | — | — | — | **no** | **no commuting classical limit**: the carrier is anticommuting, so the limit is a Grassmann-valued theory rather than a real-valued one; the classical spin in this block is a rotor variable, not a spinor field |
| $\mathrm{SU}(1)=\{e\}$ | $1$ | Classical vector fluid | — | $-\rho_{\mathrm{num}}\bigl(\partial_{t^{\prime}}\xi_{\mathrm{pot,clb}}+\alpha_{\mathrm{clb}}\partial_{t^{\prime}}\beta_{\mathrm{clb}}+\tfrac12(\partial_{\imath}\xi_{\mathrm{pot,clb}}+\alpha_{\mathrm{clb}}\partial_{\imath}\beta_{\mathrm{clb}})^{2}+\mathcal{E}(\rho_{\mathrm{num}})\bigr)$ | — ($\alpha_{\mathrm{clb}},\beta_{\mathrm{clb}}$ are Clebsch potentials, not gauge potentials) | **no** | **no** | **yes** | **not viscous**: the same Helmholtz obstruction |

### 6.12 Gravity

**The group:** $\mathrm{Diff}(M)$, no internal group. $\dim=\infty$, **Lines: 4** (4 occupied, 0 empty). *The metric is its own connection; there is no internal index to gauge.*

**The metric is its own connection.** There is no internal group, so the group column records the diffeomorphisms and the density is written with $\sqrt{\lvert\det G\rvert}$ and covariant derivatives. Four lines: the exact functional with its quadratic truncation, and Maxwell, Dirac and Klein–Gordon minimally coupled.

**$\Lambda$ is not a mass.** It has dimension four and enters as an energy density; calling it a mass would make the cosmological constant a particle. The spin-$2$ line is therefore `no` in the mass column despite being the one line where a constant with the units of curvature sits in the density.

**$\xi R\digamma_{\mathrm{scf}}^2$ is not a mass either.** It has the shape of a mass term — field squared, no derivative of the field — and the coefficient of a coupling. The distinction is the one §4 draws twice: what pairs, and with what dimension — and whether the coupling touches it.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{Diff}(M)$, no internal group | $2$ | Exact Einstein–Hilbert; its quadratic part | $\tfrac{1}{2\kappa^{2}}\sqrt{\lvert\det G\rvert}(R-2\Lambda)$ — **the metric is the connection**, so gauge and matter coincide here | — | — internal (there is no internal group; the metric's coupling to the other lines is their own $\sqrt{\lvert\det G\rvert}$) | **no** — $\Lambda$ has $[\Lambda]=4$ and is not a mass | **the same** | **yes** | **not renormalisable**: the quadratic part is the truncation that is quantised, and it is not the whole functional |
| $\mathrm{U}(1)_{\mathrm{em}}$ | $1$ | Maxwell, minimally coupled | $-\tfrac14\sqrt{\lvert\det G\rvert}\sum_{\imath,\jmath}F_{\imath\jmath}F^{\imath\jmath}$ — the metric is already inside | — | $\sqrt{\lvert\det G\rvert}$ and the raised indices $g^{\imath\jmath}$ — the metric acting on the photon | **no** | **no** | **yes** | **not a new term**: $\sqrt{g}F F$ is the flat action with the volume element and indices changed |
| $\mathrm{U}(1)_{\mathrm{em}}$ plus the $\mathrm{SO}(1,3)$ spin connection | $\tfrac12$ | Dirac, minimally coupled | — | $\bar\digamma_{\mathrm{fer}}(i\gamma_{\imath}\partial_{\imath}-m)\digamma_{\mathrm{fer}}$ | the spin connection inside $D_{\imath}=\partial_{\imath}+\tfrac18\omega_{ab,\imath}[\gamma^{a},\gamma^{b}]$, and $\sqrt{\lvert\det G\rvert}$ | **yes** — $m$ | **the same** | **yes** | **not minimally coupled in the naive sense**: the spin connection is required, so the coupling is fixed and not chosen |
| $\mathrm{SU}(1)=\{e\}$ | $0$ | Klein–Gordon, minimally coupled | — | $\tfrac12\sum_{\imath}(\partial_{\imath}\digamma_{\mathrm{scf}})^{2}-\tfrac12m^{2}\digamma_{\mathrm{scf}}^{2}$ | $\sqrt{\lvert\det G\rvert}$, $g^{\imath\jmath}$, and the coupling $\tfrac12\xi R\digamma_{\mathrm{scf}}^{2}$ — a coupling, not a mass | **yes** — $m^{2}$ | **the same** — $\xi R\digamma_{\mathrm{scf}}^{2}$ is a coupling and not a mass | **yes** | **not conformally invariant for arbitrary $\xi$**: the $\xi R$ coupling is a free parameter |

### 6.13 Outside the roster: spin $\tfrac32$ and above

**The group:** none: the field is outside the roster. **Lines: 2** (0 occupied, 2 empty). *Outside the carrier roster.*

**Outside the roster, and the two lines that carry the audit's only real absences.** The carrier scheme ends at spin $2$, the symmetric square of the vector carrier, so nothing above it is a line of this ledger.

**The $\tfrac32$ line is the subtle one, and it was wrong here before.** The family has the **Rarita–Schwinger equation** but not the **Rarita–Schwinger action**: the standard functional $S_{\mathrm{RS}}=\int\bar\Xi_{\mathrm{wfn},\imath}\bigl(i\gamma_{\imath\jmath\rho}\partial_\rho-m\gamma_{\imath\jmath}\bigr)\Xi_{\mathrm{wfn},\jmath}$ is the literature's, and no element of $\mathbb{B}$ that contracts the vector index against the chiral structure — the object the two multipliers need — has been constructed. **What is missing is the density's biquaternionic form, not the term.** An earlier version instead argued from a reducibility of $S\otimes V=\mathbf{4}\oplus\mathbf{2}$; that argument was wrong, and the narrower statement is the one the corpus supports.

| the group | spin | the action | $\mathcal{L}_{\mathrm{gauge}}$ | $\mathcal{L}_{\mathrm{matter}}$ | $\mathcal{L}_{\mathrm{coupling}}$ | a mass factor, coupling off | a mass factor, coupling on | exists | what is not the case |
|---|---|---|---|---|---|---|---|---|---|
| — | $\tfrac32$ | Rarita–Schwinger, imported | — | — | — | — | — | **no** | **the action is named and not written**: the standard functional $S_{\mathrm{RS}}=\int\bar\Xi_{\mathrm{wfn},\imath}\bigl(i\gamma_{\imath\jmath\rho}\partial_\rho-m\gamma_{\imath\jmath}\bigr)\Xi_{\mathrm{wfn},\jmath}$ is the literature's, and no element of $\mathbb{B}$ that contracts the vector index with the chiral structure — the object the two multipliers need — has been constructed, so no biquaternionic density exists. The field is imported as $S\otimes V=4\oplus2$ with its constraint, so this is an absence in the algebra and not in field theory |
| — | $\geq\tfrac52$ | nothing | — | — | — | — | — | **no** | **no carrier in the roster**: the frame construction ends at spin $2$, the symmetric square of the vector carrier. Fronsdal free fields and Vasiliev theories exist outside it, and interacting massless higher spin in flat space is constrained by no-go theorems; neither statement supplies a carrier here |

## 7. The functionals, written out

**Written here rather than cited, because whether an article holds them is not the question.**

**Primordial, one coupling on fifteen generators**, with $D_{\imath}=\partial_{\imath}-ig_4\sum_{a=1}^{15}A_{a,\imath}t_{a}$:

$$
\mathcal{L}
=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}
+\sum_{f}\bar\xi_{f}\Bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}\Bigr)\xi_{f}
+\operatorname{tr}\bigl(D_{\imath}Ξ\bigr)^{\dagger}\bigl(D_{\imath}Ξ\bigr)-V(Ξ)
+\mathcal{L}_{\mathrm{gf}}+\mathcal{L}_{\mathrm{gh}}+\mathcal{L}_{\mathrm{Yuk}}
$$

with $V(\Xi)=\mu_{\Xi}\operatorname{tr}\Xi^2+\mu_2^2(\operatorname{tr}\Xi)^2+\lambda_1\operatorname{tr}\Xi^4+\lambda_2(\operatorname{tr}\Xi^2)^2+\lambda_3(\operatorname{tr}\Xi)^2\operatorname{tr}\Xi^2+\lambda_4(\operatorname{tr}\Xi)^4$. It gives one equation $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=+g_4j_{a,\jmath}$ and fifteen Gauss laws, with $15\times2$ connection degrees of freedom, $32$ fermion states and $16$ real scalars.

**Electroweak, both phases in one density**, since the second is the first with the vacuum inserted:

$$
\mathcal{L}_{\mathrm{EW}}=-\tfrac14W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14B_{\imath\jmath}B_{\imath\jmath}
+\bigl(D_{\imath}\omicron\bigr)^{\dagger}\bigl(D_{\imath}\omicron\bigr)-V(\omicron)
+\sum_{f}\bar\digamma_{\mathrm{fer},f}\bigl(i\gamma_{\imath}D_{\imath}\bigr)\digamma_{\mathrm{fer},f}
-\sum_{\alpha\beta}\Bigl(y^{u}_{\alpha\beta}\bar q_{\alpha}\tilde H u_{\beta}
+y^{d}_{\alpha\beta}\bar q_{\alpha}H d_{\beta}
+y^{e}_{\alpha\beta}\bar\ell_{\alpha}H e_{\beta}+\text{h.c.}\Bigr)
$$

**Gravity, the exact functional and its quadratic part:**

$$
S=\frac{1}{2\kappa^{2}}\int\mathrm{d}^{4}x\,\sqrt{\lvert\det G\rvert}\,\bigl(R-2\Lambda\bigr)
\qquad
S^{(2)}=\frac{1}{2\kappa^{2}}\int\mathrm{d}^{4}x\Bigl\{-\tfrac12\partial_{\imath}h_{\imath\jmath}\partial_{\imath}h_{\imath\jmath}
+\partial_{\imath}h_{\imath\jmath}\partial_{\jmath}h-\partial_{\imath}h_{\imath\jmath}\partial_{\imath}h_{k\jmath}
+\tfrac12\partial_{\imath}h\partial_{\imath}h\Bigr\}
$$

**Force-Free, Proca and Dirac**, in the corpus's own notation:

$$
\mathcal{L}_{\mathrm{Proca}}=\tfrac12\operatorname{Re}\operatorname{Sc}\bigl(\tilde F\tilde F\bigr)
-\tfrac12 4\pi^{2}\nu_m^{2}\bigl\langle\tilde A_\Phi\bigr\rangle^{\natural}
\qquad
S_{\mathrm{Dirac}}=\int\operatorname{Re}\operatorname{Sc}\Bigl[\tilde\Xi_L^{*}\tilde\nabla^{\natural}\tilde\Xi_L
+\tilde\Xi_R^{*}\tilde\nabla\tilde\Xi_R-2\pi\nu_m\bigl(\tilde\Xi_L^{*}\tilde\Xi_R+\tilde\Xi_R^{*}\tilde\Xi_L\bigr)\Bigr]
$$

**Electromagnetism, the free functional, its charged fermion and its charged scalar:**

$$
S_{\mathrm{Max}}=\int\tfrac{\epsilon}{2}\operatorname{Re}\operatorname{Sc}\bigl(\tilde F\tilde F\bigr)
\qquad
\mathcal{L}_{\mathrm{QED}}=\bar\digamma_{\mathrm{fer}}\bigl(i\gamma_{\imath}D_{\imath}-m\bigr)\digamma_{\mathrm{fer}}-\tfrac14F_{\imath\jmath}F_{\imath\jmath}
\qquad
\mathcal{L}_{\mathrm{sQED}}=\bigl(D_{\imath}\digamma_{\mathrm{hgg}}\bigr)^{\dagger}\bigl(D_{\imath}\digamma_{\mathrm{hgg}}\bigr)-V(\digamma_{\mathrm{hgg}}^{\dagger}\digamma_{\mathrm{hgg}})-\tfrac14F_{\imath\jmath}F_{\imath\jmath}
$$

**Klein–Gordon, Schrödinger, Yang–Mills**, in their standard shapes:

$$
S_{\mathrm{KG}}=\int\Bigl[\tfrac12(\partial\digamma_{\mathrm{scf}})^{2}-\tfrac12 m^{2}\digamma_{\mathrm{scf}}^{2}\Bigr]
\qquad
S_{\mathrm{Sch}}=\int\mathrm{d}t\,\Bigl\langle\digamma_{\mathrm{stt}}\Bigl|\,i\hbar\partial_t-H\,\Bigr|\digamma_{\mathrm{stt}}\Bigr\rangle
\qquad
S_{\mathrm{YM}}=-\tfrac12\int\mathrm{d}^{4}r\,\operatorname{Tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\Bigr)
$$

## 8. Corrections this audit records against its own earlier versions

**Six, and each was a falsehood rather than a nuance.** They are listed because an audit whose errors are not written down is not an audit.

| the earlier claim | why it was wrong |
|---|---|
| Electromagnetism is empty at all three spins | **filing was mistaken for existence.** Maxwell's functional varies to $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, and the category has a Dirac and a charged-scalar action too |
| $\mathrm{SU}(3)$ declines a scalar; no scalar couples to a gluon | **the Faddeev–Popov ghost is a spin-$0$ colour octet in the QCD display**, and the axion couples through $G\tilde G$. What is true is narrower: this roster's spin-$0$ carrier is the singlet line |
| the spin-$\tfrac32$ line has no irreducible carrier, $S\otimes V=\mathbf4\oplus\mathbf2$ | **the family has the Rarita–Schwinger equation and not the action.** The reducibility argument was wrong; what is missing is the biquaternionic density |
| Force-Free spin $1$ is "free Maxwell; free Proca", differing by the mass alone | **there is no Maxwell line in Force-Free.** At $\nu_m\to0$ the shift symmetry appears, a mode is lost, and the object becomes a connection — a different category, not the same line at zero mass |
| the strong spin-$\tfrac12$ line is "not in a triplet module" | **quarks are colour triplets** in standard QCD, gluons octets. The corpus's claim is about which *module* carries the triplet, not that the representation is absent — and the cell said the second |
| the axion "couples through $GG$ and $G\tilde G$" | **it is one operator, the CP-odd one.** A CP-even scalar couples through $GG$; the axion is a pseudoscalar and its coupling is $G\tilde G$ |

## 9. What this audit does not claim

**It does not claim a category lacks a Lagrangian.** Every category has one at every spin that has a carrier.

**It does not claim an empty line can be filled by writing harder.** The $\tfrac32$ line fails on the algebra's own terms, the line above spin $2$ on the roster, the NRNQ $\tfrac12$ line on the absence of a real-valued classical limit.

**It does not claim a declined term empties a line.** Three terms are forbidden — two connection masses and a quartet Yukawa — and each sits in a category that keeps its action.

**It does not claim spin fixes the functional.** Spin, stage and mass are three inputs: Klein–Gordon and Schrödinger are both spin $0$; Maxwell and Proca both spin $1$; Dirac and Pauli both $\tfrac12$. **And it does not claim the term count is invariant**: a written count is a presentation, and the invariant count is modulo total derivatives, field redefinitions and the equations of motion — sixty parameters to nineteen in the Standard Model.

## Further Reading

- `articles_physics/the-lagrangian-and-the-electromagnetic-field.md` — the Maxwell functional and its variation.
- `articles_physics/the-lagrangian-and-the-proca-equation.md` — the free Proca functional, and why the mass is not a choice.
- `articles_physics/the-lagrangian-and-the-coupled-proca-equation.md` — what the coupling adds, and the mass term's invariance.
- `articles_physics/the-lagrangian-and-the-topologically-massive-connection.md` — the topological mass and its derivative count.
- `articles_physics/the-lagrangian-and-the-primordial-model.md` — the $\mathrm{SU}(4)$ block and its normalisation.
- `articles_physics/the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md` — the QCD block and its Feynman rules.
- `articles_physics/the-lagrangian-and-the-electroweak-theory.md` — the electroweak action.
- `articles_physics/the-standard-model-and-the-lagrangian-four-sectors-in-one-expression.md` — the four sectors in one expression.
- `articles_physics/antilinear-structure-and-the-two-kinds-of-mass-in-biquaternionic-form.md` — why a mass must pair with another field.
- `articles_physics/the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.md` — the exact functional and its boundary term.
- `articles_physics/what-a-group-can-accept-a-carrier-must-transform-in-a-representation.md` — the acceptance test behind the declined terms.
- `articles_physics/the-carrier-roster-three-spins-and-no-fourth.md` — why there is no carrier above spin $2$.
- `articles_physics/the-inverse-problem-of-the-calculus-of-variations-helmholtz-conditions.md` — the theorem behind the viscous exclusion.
