# __Relativistic Non Quantum Approximation as a Particular Case of the SMEFT Lagrangian: The Loop Cut Alone, the Amplitude That Varies Slowly, and the Ledger That Does Not Move__

----> <a href="../articles_physics_simplified/relativistic-non-quantum-approximation-as-a-particular-case-of-the-smeft-lagrangian-the-loop-cut-alone-the-amplitude-that-varies-slowly-and-the-ledger-that-does-not-move_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** This band is the Standard Model's classical limit, the corner that cuts the loop coordinate and keeps the velocity coordinate. It was a category of the menu of its own until the migration, and "category" below names the band, which is now the ladder under that corner. The complete Lagrangian becomes its own tree value — every one of the forty-nine rows survives, with every coefficient at its tree value, and what is struck is the sum of loop corrections that no row of the display contains. The result is relativistic classical field theory: Maxwell and Yang–Mills, Proca, the Dirac equation read as a classical spinning particle, a Klein–Gordon equation, and the classical mechanics that follows from each.

**The answer.**

$$
\boxed{\;
\begin{aligned}
&\text{rows: } 49\to49 &&\text{the loop is struck and no row is}\\
&\text{parameters: } 19\to19 &&\text{cutting a correction adds and removes nothing}\\
&\text{error: } \alpha/\pi,\ \alpha_s/\pi &&\text{the size of the first loop that is dropped}\\
&\text{truncation: } \varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi L) &&\text{a ratio, not a constant}
\end{aligned}
\;}
$$

The difficulty, and it is the reason this article exists. Case $2$ is the section's classical limit, written throughout as a limit on the constant. The corpus writes the same corner as $\varepsilon_{\mathrm{cls}}\to0$, the action in units of the quantum, and **that is the operation it can perform**: the constant enters only where an element is identified with a quantity, so only a ratio of it carries a small value. The section's own article on the passage — [The Non-Quantum Limit of the Biquaternion Model](the-non-quantum-limit-of-the-biquaternion-model.html) — shows that a limit on $\frac{h}{2\pi}$ at fixed mass is a limit on $1/\nu_m$, which **deepens** the mass term instead of removing it, and that at fixed wavelength it collapses the shell onto $\beta\to0$, which is a member of the velocity family and not a second limit. So the lattice's coordinate, the action in units of the quantum, and the cut this article performs, the amplitude's gradient, carry the same number on a solution of the category. They are two ratios and take two subscripts, $\varepsilon_{\mathrm{cls}}$ and $\varepsilon_{\mathrm{ad}}$, and the placement of this category is only honest if both are named.

The reconciliation in one sentence. The cut is made on the **amplitude's gradient** and not on a constant: a state written as an amplitude and a phase carries one dimensionless number, $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi L)$ with $L$ the length over which the amplitude varies, and when $\varepsilon_{\mathrm{ad}}$ is small the phase obeys the Hamilton–Jacobi equation alone while the amplitude obeys a transport equation. That is Case $2$ executed on solutions rather than on the Lagrangian's coefficients, and it is the corpus's answer to a coordinate it cannot move directly.

**What the article does.** It places the category in the lattice and names the four quadrants (§*The Corner and the Category*). It says what the loop cut does and does not remove, and why the corner is not the free layer (§*What the Loop Cut Removes, and What It Does Not*). It states why the cut falls on the gradient rather than on $\frac{h}{2\pi}$ (§*Why the Cut Is Not on $\frac{h}{2\pi}$*). It gives the ledger, and the ledger is the article's central result because **it does not move** (§*The Ledger That Does Not Move*). It reports what the corpus derives and what it admits it adds (§*The Speed Is Derived and the Mass Is Added*). It says what the category cannot do (§*What the Category Cannot Do*). It states the two error bars and why they are two (§*Two Error Bars and Two Coordinates*). And it places the corners that appear *inside* the category (§*The Corners Inside It*).

## The Corner and the Category

The four corners that share the pair of coordinates are the four quadrants of one plane, and this one is the quadrant with the loop cut.

| | $\varepsilon_{\mathrm{cls}}$ kept | $\varepsilon_{\mathrm{cls}}\to0$ |
|---|---|---|
| $v/c$ kept | *Relativistic Quantum Theory*, Case $1$ | this category, Case $2$ |
| $v/c\to0$ | *the non-relativistic limit*, Case $4$ | *the composite corner*, Case $3$ |

The two checks that fix the row and the column.

*The row.* No article here sets $v/c$ to zero as a definition. The Dirac equation is kept with $\gamma_{0}$ and $\gamma_i$ on the same footing, the Proca equation is kept with its four-vector, and the fluid articles keep the relativistic transport. A category that had cut the velocity would begin with the Pauli equation rather than end at it.

*The column.* Every result is at tree order. The anomalous moment is **zero** here against $1.1597\times10^{-3}$ measured, the couplings are constants rather than functions of scale, and the $h\to\gamma\gamma$ amplitude is exactly zero. The absence of these three is the column's signature, and no velocity cut produces it.

The corner and the category are not the same object, and the difference is the one the section has already taught. [Classical Relativity: The Corner with No Quanta](../articles_internal/archives/Approximations/classical-relativity-the-corner-with-no-quanta.html) writes Case $2$ of the **whole display**: all forty-nine rows, twelve fermions, four vectors, one scalar. This category takes one carrier at a time — a section for spin $1$, a section for spin $\tfrac12$, a section for spin $0$ — exactly as *Relativistic Quantum Theory* does. So the relation between the corner article and this one is the relation between the display and one of its carriers, and the pair of articles for Case $1$ has the same shape: a placement in *Generalities* and a ledger in *Particular Cases and Approximations*.

A reader should therefore not look here for the $W$ and the $Z$. They are in the corner article, which is the Case-$2$ statement about the display. They are absent here for the reason they are absent in the quantum case: the category carries an abelian charge on one field, and the non-abelian carriers belong to the display.

## What the Loop Cut Removes, and What It Does Not

The cut is on a sum that is not a list of rows, and this is the sharpest statement in the corner article. Write the display as its tree value plus the loop corrections, then strike the second term:

$$
\mathcal L=\underbrace{\mathcal L^{(4)}}_{\text{the census}}+\sum_{n\ge1}\left(\frac{h}{2\pi}\right)^{n}\mathcal L_n
\;\xrightarrow{\ \varepsilon_{\mathrm{cls}}\to0\ }\;
\mathcal L_{\mathrm{class}}=\mathcal L^{(4)} .
$$

No term of $\mathcal L_n$ is a row of the census. A loop correction changes a *coefficient* — $g-2$, a beta function, an amplitude that vanishes at tree level — and a coefficient is not a piece of the Lagrangian. So the cut removes no row, and the display below the arrow is the full forty-nine.

Four things a reader expects to lose and does not.

| Kept | Because |
|---|---|
| Lorentz invariance | $v/c$ has not moved |
| spin and its precession | the BMT equation is a tree-level equation, and Thomas precession is a tree-level kinematic effect |
| antiparticles | $v/c$ has not moved, so the Dirac sea and pair creation remain |
| the interaction | every vertex of the display is a tree-level vertex |

The fourth is the one that separates this corner from the free layer, and the separation is easy to get wrong. [De-Gauging](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html) reaches *Biquaternion Universe Standard Model Force-Free* by taking the couplings to zero along a ray, and that is a **specialisation**: parameters move and the charge decouples. Case $2$ is an expansion: no parameter moves and nothing decouples. The two operations compose without commuting in content — the free layer at tree level is a legitimate further corner, but it is not this one.

A consequence worth stating because it corrects a common expectation. It is usual to describe a classical limit as "no decays". **That is false here.** A tree-level decay is a classical process in this sense, and its width is computable in the corner: the $W$, the $Z$, the $h$ and the $t$ all decay at tree level and those widths are in. What the corner cannot produce is a width that exists only because of a loop — the photon's, the gluon's, the neutrino's in the massless limit, and the whole $h\to\gamma\gamma$ channel.

## Why the Cut Is Not on $\frac{h}{2\pi}$

The algebra contains no $\frac{h}{2\pi}$, and the argument is three rows long.

| Where $\frac{h}{2\pi}$ appears | With the algebra's numbers | What a limit on it does |
|---|---|---|
| the mass term | $\nu_m=mc/h$, $\;-\langle\tilde\Upsilon_\Phi\rangle_\natural=4\pi^2\nu_m^2$ | $\nu_m\to\infty$: the mass term diverges |
| the phase | $S_{\tilde\Xi}/h=\mathrm{Sc}(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural})$ | a pure number; nothing left to move |
| the bracket | $[x,p]=i\frac{h}{2\pi}$ | it vanishes, giving the Poisson bracket |

The three rows do not agree, and that is the whole argument. The third is the classical result one wants; the first is its opposite, since $\Box_\Phi-4\pi^2\nu_m^2$ stiffens until propagation is suppressed. **One knob cannot deliver both**, so the naive limit on the constant is not the operation the section's coordinate names.

What the corpus does instead is state the smallness as a gradient. The two inequalities are the truncation, and they are stated separately because they do different work:

$$
\frac{\lvert\vec\nabla_\Phi\ln A\rvert}{2\pi\nu_\Phi}\sim\varepsilon_{\mathrm{ad}},
\qquad
\frac{1}{4\pi^{2}\nu_\Phi^{2}}\left\lvert\frac{\Delta_\Phi A}{A}\right\rvert\sim\varepsilon_{\mathrm{ad}}^{2}.
$$

The first drops the quantum term from the momentum; the second drops the quantum potential from the Hamilton–Jacobi equation. Both are needed, and the corpus states them separately in every article of the category rather than once for all.

Two distinctions follow, and a reader who conflates them will mis-size the error.

The limit is not the approximation. The limit says which equations survive as $\varepsilon_{\mathrm{ad}}\to0$; the approximation says how much of the discarded term is put back and what the putting back costs. A limit has a discarded term that is not bounded; an approximation has a remainder of order $\varepsilon_{\mathrm{ad}}^{N+1}$ on a region.

The approximation needs a domain and the limit does not, because the truncated equation holds on a region of a solution and never on the whole solution: the ratio $\varepsilon_{\mathrm{ad}}^{2}\lvert x^{2}/4\sigma^{2}-\tfrac12\rvert$ reaches one at $x\simeq2\sigma/\varepsilon_{\mathrm{ad}}$ for every $\varepsilon_{\mathrm{ad}}$.

And the classicality length is $\varepsilon_{\mathrm{ad}}$'s, not the mass length's. The corpus is explicit: $\delta=\varepsilon_{\mathrm{ad}}\lvert\vec p\rvert/(mc)<\varepsilon_{\mathrm{ad}}$, so the limit implies the one-particle window and the window does not imply the limit. The two lengths differ by $1/(\gamma\beta)$, which is $99.995$ at the working point — so a reader who took $1/\nu_m$ as the classicality length would put the boundary at $3.86\times10^{-13}\ \mathrm{m}$ where the corpus puts it at $3.86\times10^{-11}\ \mathrm{m}$.

The consequence for the lattice is exact and worth writing plainly: the category's corner is $\varepsilon_{\mathrm{cls}}\to0$, the action in units of the quantum, and the cut computed here is the amplitude's gradient, $\varepsilon_{\mathrm{ad}}=\lambda/(2\pi L)$. On the free solutions of the category the two numbers are equal, because the action over a length $L$ is $pL$; they are still two ratios, one counting the action in quanta and one counting oscillations inside a length, and an article that writes one where the other is meant is a defect.

## The Ledger That Does Not Move

This is the article's central result, and it is a statement about the whole section.

| Category | Kind of move | Rows | Parameters |
|---|---|---|---|
| De-Gauging | specialisation | $49\to29$ | $19\to10$ |
| The Electromagnetic Projection | specialisation | $49\to20$ | $19\to10$ |
| Relativistic Quantum Theory | restriction | $49\to5$ | $19\to4$ |
| This category | expansion | $49\to49$ | $19\to19$ |

The three other moves all change the count and this one does not, and the reason is in the census's own definition. A parameter is a number a row is multiplied by; a row is a piece of the Lagrangian. Cutting a loop changes neither a row nor a multiplier — it changes what the multiplier *is* at the order computed. So the $\frac{h}{2\pi}$ coordinate is the only one of the section's four moves that leaves no trace in the ledger.

Two consequences, and both are useful.

First, a ledger cannot tell the two categories apart. *Relativistic Quantum Theory* and this category have the **same** five rows in all — a curvature or kinetic per carrier, the scalar's kinetic, a fermion kinetic, a mass per carrier, and the vertex where the carrier is charged — and the **same** four parameters: three masses and the charge. An auditor counting rows and parameters would find Case $1$ and Case $2$ identical. The categories are distinguished by one act, the striking of the loop sum, and by nothing else that a count can see.

Second, the discriminator is the error bar and not the content, and this inverts the RQT article's diagnostic. For *Relativistic Quantum Theory* the discriminator against its neighbours was a **row**: the pair survives, so the category is not Case $4$. Here there is no row to point at, because all the rows survive either way. The discriminator is a number that is zero here and non-zero one quadrant over: $a_e=0$ against $1.1597\times10^{-3}$, the beta functions constant rather than running, the $h\to\gamma\gamma$ amplitude exactly absent. Case $2$ is the corner you detect by computing something and finding zero.

One ledger difference does survive, and it is worth naming so it is not mistaken for an accident. The category's spin-$0$ block keeps **the mass term alone** as its potential, and the corpus states the reason as a rule: *a limit cannot admit a potential that the full action did not have, and the full action's potential is the mass term alone.* So the scalar here is free, and its self-couplings are absent — not because the loop cut removed them, but because they were never rows of the action the cut was applied to. A truncation is not a place to add a potential, and the article that derives this states it as the selection rule of the limit.

## The Speed Is Derived and the Mass Is Added

The category's constants are not all of one kind, and the corpus is unusually explicit about which is which.

The speed is derived, and the derivation is algebraic. [The Light Cone as the Biquaternion Zero-Divisor Cone](the-light-cone-as-the-biquaternion-zero-divisor-cone.html) shows that the set on which the biquaternion norm vanishes is the light cone of the material sector, and that the propagation speed is $c$ in every inertial frame, from the multiplicativity of the norm. So $c$ is not a parameter of this category and not even a unit it assumes: it is a consequence of the algebra's norm, and it arrives with the cone.

The mass is added, and the corpus says so rather than deriving it. [The Null Four-Momentum](the-null-four-momentum.html) draws the division at the outset: the cone **marks** the massless case, exactly and non-trivially, but **the cone does not choose it**. Masslessness is represented and is an input. The mass term is added to the action, and its constant is a number the framework does not produce.

Third, $\frac{h}{2\pi}$ does not appear at all. Not derived, not added, and not assumed: the algebra carries no element for it, and the constant enters only where an element is identified with a quantity. This is why the previous section's operation had to fall on a gradient, and it is why the category can be Case $2$ at all: a theory with no $\frac{h}{2\pi}$ in it is a theory in which the loop sum is not written down.

Stated as the ledger, therefore.

| Constant | Status here |
|---|---|
| $c$ | derived from the multiplicativity of the norm |
| $m$ | added; an input the cone marks but does not choose |
| $\frac{h}{2\pi}$ | absent; the algebra has no element for it |
| $e$ | inherited from the projection, primitive as in *Relativistic Quantum Theory* |

A reader comparing this table with the quantum article's will find it nearly the same and differently justified. There, $h$ and $c$ were units rather than parameters, on the census's test that neither multiplies a row. Here the corpus can say something stronger about $c$ — that it is not assumed at all — **and something weaker about $\frac{h}{2\pi}$**: not a unit, but a constant the algebra cannot represent.

## What the Category Cannot Do

Five refusals, and each is a named zero rather than an imprecision.

| Cannot produce | Its value here | Its measured value |
|---|---|---|
| the anomalous moment $a_e$ | $0$ | $1.1597\times10^{-3}$ |
| running of a coupling | none; couplings are constants | $\alpha_s$ moves by $\sim9\%$ per decade |
| $h\to\gamma\gamma$ | $0$ | $\mathrm{Br}\approx2.3\times10^{-3}$ |
| the Lamb shift | $0$; $2s_{1/2}$ and $2p_{1/2}$ degenerate | $1057.845\ \mathrm{MHz}$ |
| vacuum polarisation, hence screening | none; $\alpha$ is a number | the muon's hadronic and electroweak pieces |

The third and the fifth are structural and not numerical. No order of the category's own expansion produces the $h\to\gamma\gamma$ vertex, because the vertex exists only as a loop; and no order of it produces a screening charge, because screening is the vacuum's polarisation and the vacuum here has no pairs to polarise at the order computed. These are refusals of kind, not of accuracy, and the distinction is the same one the quantum article draws between an error bar and a scope.

Two refusals belong to a different list, since they are about the algebra and not about the loop.

No interference between two rays. [The Non-Quantum Limit](the-non-quantum-limit-of-the-biquaternion-model.html) makes the point in the corpus's own terms: the divide is placed in a **count** of partitions, not in the presence of a wave. A single ray is one partition carrying the excitation with no second to sort, and that is the classical class. A superposition of two rays is two partitions. So the limit removes the second partition and not the wave, and classical optics performs the same passage — which is why the mathematics alone does not settle it and the count does.

No sector in which the limit exists. The corpus states where the passage fails, and a reader should not assume the category is uniform across the algebra's sectors.

## Two Error Bars and Two Coordinates

The category carries two truncations, and they are independent.

The loop cut's error is the size of the first loop dropped. For an electroweak observable it is $\mathcal O(\alpha/\pi)=2.3\times10^{-3}$; for a QCD observable $\mathcal O(\alpha_s/\pi)\approx3.8\%$. A process involving both is a $4\%$ calculation, and quoting $10^{-3}$ for it would be false. The category is therefore a $1\%$-level theory of the electroweak sector and a $4\%$-level theory of the strong sector, and the difference between those two sentences is the whole content of the budget.

The gradient cut's error is $\varepsilon_{\mathrm{ad}}$, and it is an inverse length. It is set by the problem through $L$, the length over which the amplitude varies, and it is not a constant of nature.

The lattice's rule applies and gives the combination. Errors from independent coordinates add in quadrature; errors from one coordinate do not. **$\varepsilon_{\mathrm{ad}}$ and $\alpha/\pi$ are independent** — one is a property of the state, the other a property of the theory — so a prediction carries both, and the larger dominates.

And the radius of usability is a comparison, not a threshold. The corner is usable while the observable's loop correction is smaller than the effect being discussed: for a parity-violating asymmetry at tree level the correction is a few per cent and the corner is adequate; for a magnetic moment the correction is the entire signal and the corner is useless. That sentence is the error bar's operational form, and it is the one to quote.

## Four Quadrants, and a Category That Is a Union

**Two cuts that do not imply one another give four quadrants, not two.** One removes the quantum loop, the other removes the relativistic correction; a theory can keep either, both or neither, so the plane has four cells and no cell is a degenerate case of its neighbour. **The category named by this article is the union of two parents** — the relativistic classical band and the non-quantum limit of a relativistic theory — and the union is a genuine one: a member may be reached from either side, and the two routes need not agree on every term.

**Two consequences follow, and both are checks rather than remarks.** A claim about the category has to be verified on **both** routes, because a property of each parent need not survive the union when the two derivations differ on a subleading term. And a term that one cut removes and the other keeps is a term the category does not remove at all — it is inherited from whichever parent keeps it, which is why the ledger must be read per quadrant and not per category.

## The Corners Inside It

A case that has cut nothing in the velocity cannot be uniform in content, and this category carries two of the section's other cases inside it — as neighbouring objects, beside the equations they derive from.

| Inside this category | Its case | Where it sits |
|---|---|---|
| the Pauli equation | $3$ and $4$: the velocity cut | *Spin $\tfrac12$ origin*, in *The action* beside the Dirac equation |
| Thomas precession and the BMT equation | $5$: the adiabatic corner | *Spin $\tfrac12$ origin*, in *The applications* |
| the central scalar's classical dynamics | $2$ itself, applied to a potential | *Spin $0$ origin*, in *The applications* |

Each is a check in the discipline's sense, and the corpus's own device is to place it as a neighbouring object beside the equation it derives from: an independently known result, reproduced by a move the article states. The alternative would be to derive it silently and lose the audit trail.

The Pauli article is the most informative of the three, because it is the one that changes row. *The Lagrangian and the Pauli Equation* is a Case-$3$ or Case-$4$ object — it has cut the velocity — and it sits in a Case-$2$ category, in the same subsection as the Dirac equation it reduces. **That is not an inconsistency**: it is the section's answer to a reader who asks whether a category can contain a corner other than its own. It can, provided the article says which corner it is, and the corpus's habit of placing such articles beside their parent rather than in a separate category is that statement.

The fluid subsections are the one place where the category's menu does not yet carry what this table would predict. They exist as headings and hold no articles, so the fluid reading of Case $2$ is stated in the corner article rather than here. The fluid block itself was written one quadrant over: [Non Relativistic Non Quantum Approximation](non-relativistic-non-quantum-approximation-as-a-particular-case-of-the-smeft-lagrangian-the-double-cut-the-thomas-half-and-the-corner-everything-falls-into.html) carries the Euler and continuity equations, vorticity, viscosity and the reverse Madelung map, and those are the corner where the fluid is computed. A reader following the pattern here will find the subsections empty and should read them as a pointer to the quadrant below, not as a missing step in the limit.

## Checks

1. The quadrant. $\frac{h}{2\pi}$ cut and $v/c$ kept; the row is fixed by the relativistic equations, the column by the vanishing of $a_e$, the running and $h\to\gamma\gamma$.
2. The cut. The loop sum is struck; no row of the census is a loop correction, so no row moves.
3. The row count. $49\to49$ at the corner, and five rows in all across the three carriers — the same five as *Relativistic Quantum Theory*: two curvatures-or-kinetics, one scalar kinetic, one fermion kinetic, one vertex, one mass, as the carrier requires.
4. The parameter count. $19\to19$ at the corner, and four in all across the three carriers: one mass per carrier and $e$.
5. The ledger's blindness. The $\frac{h}{2\pi}$ coordinate is the only one of the four moves that changes neither rows nor parameters.
6. The discriminator. Not a row but a zero: $a_e=0$, constant couplings, no $h\to\gamma\gamma$.
7. The operation. $\varepsilon_{\mathrm{ad}}\to0$ on the amplitude's gradient, since the algebra carries no $\frac{h}{2\pi}$ to set to zero.
8. The three rows. Mass term, phase and bracket disagree under a limit on $\frac{h}{2\pi}$, so one knob cannot deliver both.
9. The two inequalities. The gradient drops the momentum's quantum term, the Laplacian drops the quantum potential; orders $\varepsilon_{\mathrm{ad}}$ and $\varepsilon_{\mathrm{ad}}^{2}$.
10. The classicality length. $\varepsilon_{\mathrm{ad}}$'s and not $1/\nu_m$'s; the two differ by $1/(\gamma\beta)=99.995$.
11. The constants. $c$ derived from the norm's multiplicativity, $m$ added, $\frac{h}{2\pi}$ absent, $e$ inherited.
12. The refusals. $a_e$, running, $h\to\gamma\gamma$, the Lamb shift, screening — five zeros with measured counterparts.
13. The partitions. One partition is classical, two are quantum; the limit removes the second and not the wave.
14. The errors. $\alpha/\pi$ and $\alpha_s/\pi$ for the loop cut, $\varepsilon_{\mathrm{ad}}$ for the gradient, added in quadrature since they are independent.
15. The neighbouring objects. The Pauli equation ($3$/$4$), Thomas and BMT ($5$), the central scalar ($2$ applied), and the fluid subsections empty because those articles were written in the fluid category.

## Summary

This category is Case $2$ of *The Particular Cases and Approximations*: the loop coordinate cut, the velocity coordinate kept, and the result the display's own tree value. The corner article states it for the whole display — forty-nine rows, twelve fermions, four vectors — and this category states it one carrier at a time, exactly as *Relativistic Quantum Theory* does for Case $1$.

The cut is on a sum and not on a list. No loop correction is a row of the census, so the cut removes no row; and since a parameter is a number a row is multiplied by, the cut removes no parameter either. The ledger therefore does not move, and this is the section's only move of which that is true: de-gauging and the projection take nineteen parameters to ten, the one-field restriction takes forty-nine rows to five, and the loop cut takes nothing anywhere. A count cannot distinguish this category from its quantum neighbour; only a zero can — $a_e=0$, couplings that do not run, a decay channel that does not exist.

The operation is not the coordinate's name. **The algebra carries no $\frac{h}{2\pi}$**, and a limit on it at fixed mass deepens the mass term, so the corpus states the smallness as a gradient on the amplitude, $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi L)$, and drops the quantum potential at order $\varepsilon_{\mathrm{ad}}^{2}$. The limit is formal and the approximation is not: the first says which equations survive, the second says what is put back and what it costs, and the truncated equation holds on a region of a solution and never on the whole solution.

Of the constants, $c$ is derived from the multiplicativity of the norm, $m$ is added and the corpus says so, and $\frac{h}{2\pi}$ is absent because the algebra has no element for it. The refusals — the moment, the running, the diphoton, the Lamb shift, the screening — are zeros of kind and not of accuracy, and the category's own error is $\alpha/\pi$ or $\alpha_s/\pi$ for the loop and $\varepsilon_{\mathrm{cls}}$ for the gradient, two independent coordinates added in quadrature.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| Case $2$ | the corner with $\varepsilon_{\mathrm{cls}}\to0$ alone; this category |
| $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi L)$ | the amplitude's inverse variation length; the corpus's truncation |
| $L$ | the length over which the amplitude varies; supplied by the problem |
| $\nu_m=mc/h$ | the mass wavenumber, the algebra's own number where a parameter count expects $\frac{h}{2\pi}$ |
| $\mathcal L^{(4)}$ | the census; the whole of this category, at tree value |
| $\mathcal L_n$ | a loop correction; a coefficient and not a row |
| $49\to49$ | the row ledger's non-move |
| $19\to19$ | the parameter ledger's non-move |

## Further Reading

- [Classical Relativity: The Corner with No Quanta](../articles_internal/archives/Approximations/classical-relativity-the-corner-with-no-quanta.html). The same corner for the whole display: the forty-nine rows, the equations sector by sector, and the five refusals.
- [Relativistic Quantum Theory: Nineteen Parameters to Four](../articles_internal/archives/Approximations/relativistic-quantum-theory-nineteen-parameters-to-four-and-the-fields-that-do-not-survive.html). The neighbour one quadrant over, and the article this one is patterned on.
- [The Non-Quantum Limit of the Biquaternion Model](the-non-quantum-limit-of-the-biquaternion-model.html). Why the cut is not on $\frac{h}{2\pi}$; the three rows; the criterion $\varepsilon_{\mathrm{ad}}$; the partition that the limit removes.
- [The Approximation Lattice](../articles_internal/archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html). Case $2$ among the eight, and the rule that a truncation keeps the parameter count.
- [The Discipline of a Limit](../articles_internal/archives/Approximations/the-discipline-of-a-limit-truncation-error-bar-arrow-and-check.html). The four requirements, and the one this corner satisfies with $\alpha/\pi$.
- [De-Gauging: Nineteen Parameters to Ten](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html). The specialisation this corner is not, and why the interaction survives here.
- [The Light Cone as the Biquaternion Zero-Divisor Cone](the-light-cone-as-the-biquaternion-zero-divisor-cone.html). Why $c$ is derived and not assumed.
- [The Null Four-Momentum](the-null-four-momentum.html). The cone marks masslessness; the mass term is added.
- [Relativistic Mechanics from the Dirac Wave](relativistic-mechanics-from-the-dirac-wave.html). The relativistic side of the expansion carried out in full.
- [The Classical Spinning Particle](../articles_internal/archives/Standard Model Approximations/the-classical-spinning-particle-the-bargmann-michel-telegdi-equation-in-biquaternionic-form.html). The BMT equation, and the Case-$5$ neighbouring object inside this category.
