# __The Schwinger–Dyson Equations and the Ward–Takahashi Identities in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Both families of exact quantum relations — the Schwinger–Dyson equations, which are the equations of motion holding inside correlation functions, and the Ward–Takahashi identities, which are Noether's theorem holding inside correlation functions — follow from one total-derivative argument whose single premise is the translation invariance of the functional measure; what the biquaternion algebra supplies is the functional derivative as the module's own gradient, the central kinetic operator that generates the hierarchy, and the central phase as its canonical symmetry whose current lives in $\mathbb{B}_{\Phi}$ — and what it cannot supply is the measure, so every identity here is conditional and its failure is the anomaly.

## The Load-Bearing Ideas

### 1. One argument, two specialisations

For a biquaternion field $\tilde\Xi$, the measure $\mathcal{D}\tilde\Xi$, and any functional $F[\tilde\Xi]$ for which the objects exist, the integral of a total derivative in field space,

$$
\int\mathcal{D}\tilde\Xi\,\frac{\delta}{\delta\tilde\Xi(x)}\Bigl(F[\tilde\Xi]\,e^{i\theta_{\mathrm{act}}}\Bigr),
$$

vanishes if the measure is translation invariant — if $\mathcal{D}(\tilde\Xi+\delta\tilde\Xi)=\mathcal{D}\tilde\Xi$ for every shift vanishing at the boundary — because the integral is then a shift of integration variable. Performing the derivative and taking the expectation in the presence of a module-valued source gives the working identity

$$
\Bigl\langle\frac{\delta F}{\delta\tilde\Xi(x)}\Bigr\rangle_{J}+2\pi i\Bigl\langle F\,\frac{\delta S}{\delta\tilde\Xi(x)}\Bigr\rangle_{J}+\bigl\langle F\,\tilde J_{\Phi}(x)\bigr\rangle_{J}=0,
$$

whose three terms are the variation of the inserted functional, the variation of the action, and the source; the whole content of both families is the specialisation of this identity — at generic $F$ it gives the Schwinger–Dyson equations, at $F$ built from a symmetry generator it gives the Ward–Takahashi identities, the distinction being which variation is nonzero. The premise is where the algebra is silent: translation invariance is an assumption about an infinite-dimensional measure that the finite-dimensional algebra does not carry — the algebra's object is the field value space $\mathbb{B}$, and the measure is a product of Lebesgue measures on the coefficients at each point, whose translation invariance is a property of the analytic regularisation, not of $\mathbb{B}$; where it holds the identities below hold, and where it fails the failure is carried by the anomaly. The one place the algebra is genuinely used: the functional derivative is defined through the pairing, $\delta F=\langle\delta F/\delta\tilde\Xi,\delta\tilde\Xi\rangle$, so it is the module's own gradient — no component index and no privileged basis enters.

### 2. The Schwinger–Dyson equations and their contact terms

Setting $F=1$ drops the derivative term and gives $\langle\delta S/\delta\tilde\Xi(x)\rangle_{J}=i\tfrac{1}{2\pi}\tilde J_{\Phi}(x)$, which at $\tilde J_{\Phi}=0$ is the quantum equation of motion $\langle\delta S/\delta\tilde\Xi(x)\rangle=0$ — not a correction to the classical equation but a change of object, an equation between expectation values holding inside the integral where the field is integrated over. Setting $F=\tilde\Xi(y_{1})\cdots\tilde\Xi(y_{n})$ gives the hierarchy: the variation of the product is a sum of products with one field removed and a delta at the point of variation, so

$$
\Bigl\langle\frac{\delta S}{\delta\tilde\Xi(x)}\tilde\Xi(y_{1})\cdots\tilde\Xi(y_{n})\Bigr\rangle_{J}
=i\frac{1}{2\pi}\Bigl(\tilde J_{\Phi}(x)\bigl\langle\tilde\Xi(y_{1})\cdots\tilde\Xi(y_{n})\bigr\rangle_{J}+\sum_{\imath\in\{x,y,z\}}\delta(y_{\imath}-x)\bigl\langle\tilde\Xi(y_{1})\cdots\tilde{Ξ}_{\mathrm{fop}}(y_{k})\cdots\tilde\Xi(y_{n})\bigr\rangle_{J}\Bigr),
$$

the divergence of the current-like object $\delta S/\delta\tilde\Xi$ equalling a source term plus *contact terms* — the contact terms being the whole of the difference between the quantum and the naive classical insertion, distributional at coincident points. In generating form, because inserting $\tilde\Xi(x)$ under the integral is applying $\delta/\delta\tilde J_{\Phi}(x)$ to $Z$, the working identity with generic $F$ is equivalent to the master equation

$$
\Bigl(\frac{\delta S}{\delta\tilde\Xi}\Bigr)\Bigl[\frac{\delta}{\delta\tilde J_{\Phi}}\Bigr]Z[\tilde J_{\Phi}]=i\frac{1}{2\pi}\tilde J_{\Phi}\,x\,Z[\tilde J_{\Phi}],
$$

the bracket meaning that the classical variation is evaluated with the field replaced by $\delta/\delta\tilde J_{\Phi}$; setting $F=1$ recovers the quantum equation of motion, and expanding both sides in powers of $\tilde J_{\Phi}$ using $Z=\exp(2\pi W/i)$ generates the whole connected hierarchy, the sign being the one that makes the $J$-expansion reproduce the free propagator $W_{\mathrm{kinetic}}^{-1}$ and not its negative. A finite-dimensional check on $K=\begin{pmatrix}2&0.3&0\\0.3&1.4&0.2\\0&0.2&1.1\end{pmatrix}$ with $J=(0.5,-0.4,0.9)$ gives $A_{\mathrm{cph}}^{-1}J=(0.322647,-0.484316,0.906239)$ and $K(A_{\mathrm{cph}}^{-1}J)=J$ to machine precision, and the two-point contact term $W_{\mathrm{kinetic}}\langle\tilde\Xi\tilde\Xi^{\mathsf T}\rangle_{J}=I+\tilde J_{\Phi}\langle\tilde\Xi\rangle_{J}^{\mathsf T}$ closes to the same accuracy.

### 3. The equations in the framework's theories

For the central-scalar action with $W_{\mathrm{kinetic}}=\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}$, the variation is $\delta S/\delta\tilde\Xi=2W_{\mathrm{kinetic}}\tilde\Xi+\delta S_{\mathrm{int}}/\delta\tilde\Xi$, so

$$
2\bigl\langle W_{\mathrm{kinetic}}\tilde\Xi\bigr\rangle+\Bigl\langle\frac{\delta S_{\mathrm{int}}}{\delta\tilde\Xi}\Bigr\rangle=0
\quad\Longleftrightarrow\quad
\bigl(\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}\bigr)\bigl\langle\tilde\Xi\bigr\rangle=-\tfrac12\Bigl\langle\frac{\delta S_{\mathrm{int}}}{\delta\tilde\Xi}\Bigr\rangle,
$$

the free expectation solving the classical equation and the interaction contributing the right-hand source; in momentum space the equation is the algebraic one $\mathcal{M}(\tilde P_{\Phi})\langle\tilde\Xi(k)\rangle=\cdots$ with the central mass-shell operator — nothing about the equation being new, the new part being the operator's address in the algebra, the centre, and the module on which the expectation is taken. For the connection the statement is the quantum Yang–Mills equation, $\langle(\sum_{\imath}D_{\imath}F_{\imath\jmath})_{a}\rangle=\langle J_{\mathrm{gf},\jmath a}\rangle+\langle J_{\mathrm{gh},\jmath a}\rangle$, with the connection content carried by the Slavnov–Taylor identities rather than by the equation, and the abelian limit giving Maxwell's equation with a field-independent Faddeev–Popov determinant. For the Dirac field the quadratic operator is not central, because the mass enters as the linear chirality-off-diagonal pairing $\tilde\nabla_{\Phi}\tilde\Xi_{R}=2\pi\nu_{m}\tilde\Xi_{L}$, $(\tilde\nabla_{\Phi})^{\natural}\tilde\Xi_{L}=2\pi\nu_{m}\tilde\Xi_{R}$; the variation therefore couples the two chiral halves and the hierarchy mixes chiralities, the same non-centrality that mixes them in the one-loop effective action and the algebraic origin of the axial anomaly.

### 4. The Ward–Takahashi identities, and the central phase as the canonical case

For a derivation $Q$ generating a one-parameter group, $\delta\tilde\Xi=Q\tilde\Xi$, whose action is invariant in the local sense $QS=\int d^{4}r\,\langle\tilde\nabla_{\Phi},\tilde J_{\Phi}\rangle_{\natural}$ with $d^{4}r=d^{4}x=c\,d^{4}r_{\Phi}$ the older measure — a total divergence — replacing the generic variation by $Q$ in the working identity and using the invariance of the measure gives $\langle QF\rangle+2\pi i\langle F\int d^{4}r\langle\tilde\nabla_{\Phi},\tilde J_{\Phi}\rangle_{\natural}\rangle=0$; at $F=1$ the current is conserved inside the vacuum, and for $F$ a product of fields, with $Q=\int d^{4}r\,q(x)$, the identity holds locally as

$$
\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial R_{\imath}}\bigl\langle j_{\imath}(r_{x})F\bigr\rangle=-\bigl\langle q(r_{x})F\bigr\rangle+\text{contact terms},
$$

the angle being $\theta_{\mathrm{act}}=2\pi\mathrm{Re}\,S$, real because the real part is taken before multiplying by $2\pi$, and the step from the action's invariance to the identity being precisely the measure invariance that can fail. The framework's canonical symmetry is the central phase, $\tilde\Xi\mapsto e^{i\theta_{\mathrm{cph}}}\tilde\Xi$ with $Q\tilde\Xi=i\tilde\Xi$, generated by the central imaginary $i$ — the algebra's continuous symmetry, because $i$ is central and $e^{i\theta_{\mathrm{cph}}}$ commutes with every element of $\mathbb{B}$. Its Noether current is

$$
\tilde J_{\Phi}=i\bigl[\tilde\Xi^{*}(\tilde\nabla_{\Phi}\tilde\Xi)-(\tilde\nabla_{\Phi}\tilde\Xi^{*})\tilde\Xi\bigr]=\sum_{\jmath}J_{\jmath}e_{\jmath}\in\mathbb{B}_{\Phi},
$$

with the Noether identity $\mathrm{Sc}((\tilde\nabla_{\Phi})^{\natural}\tilde J_{\Phi})=i\,\mathrm{Sc}[\tilde\Xi^{*}\Box_{\Phi}\tilde\Xi-(\Box_{\Phi}\tilde\Xi^{*})\tilde\Xi]$, zero on shell, and the quantum identity

$$
\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial R_{\imath}}\bigl\langle J_{\imath}(r_{x})F\bigr\rangle=-i\bigl\langle\tilde\Xi(r_{x})F\bigr\rangle+\text{contact terms}.
$$

The algebra supplies exactly three things here: the symmetry, because the centre is $\mathbb{C}$ and its unit circle is a continuous group; the current's address, in the material sector $\mathbb{B}_{\Phi}$; and the compactness of the identity, because the divergence is the scalar part of $(\tilde\nabla_{\Phi})^{\natural}\tilde J_{\Phi}$ — but not the invariance of the measure over $\mathbb{B}$-valued fields. In the abelian connection theory the central phase is the $\mathrm{U}(1)$ of $\tilde A_{\Phi}$, and its Ward identity is the vanishing of the longitudinal vacuum polarisation and the equality of vertex and wave-function renormalisation, $Z_{1}=Z_{2}$ — standard abelian results, transcribed.

### 5. The axial anomaly and the non-abelian family

The second symmetry of the free massless Dirac field is the axial rotation generated by the central sign $\chi=i\tilde Z_{\mathrm{ad}}$, whose conservation the mass breaks; the classical identity $\sum_{\imath}\varepsilon_{\imath}\partial j_{5\imath}/\partial R_{\imath}=2im\,\tilde\Xi^{\natural}\xi\tilde\Xi$ holds for the linear chirality-off-diagonal mass, and the *quantum* identity acquires the anomaly:

$$
\sum_{\imath}\varepsilon_{\imath}\frac{\partial}{\partial R_{\imath}}\bigl\langle j_{5\imath}\bigr\rangle=2im\bigl\langle\tilde\Xi^{\natural}\xi\tilde\Xi\bigr\rangle+\frac{g^{2}}{16\pi^{2}}\bigl\langle F\tilde F\bigr\rangle,
$$

the second term being the topological density; the axial current is not conserved even at $m=0$, because the fermionic measure is not invariant under the chirality rotation — exactly the failure of the measure premise, computed from the Jacobian of the rotation on the module, the algebra's part being the module's chirality structure and the trace that defines the Jacobian. The algebra does not produce the anomaly's coefficient; it locates the object whose Jacobian carries it. For Yang–Mills the identities are the Slavnov–Taylor family of the BRST symmetry, one per external leg, expressing parameter independence and the decoupling of longitudinal modes; the framework's contribution is exactly its contribution to BRST — the algebra realized by the commutator, the Jacobi identity inherited from associativity, and hence the nilpotency $s^{2}=0$ that makes the identities close — while the identities themselves, their renormalisation and the four-dimensional consistency conditions are standard and transcribed.

### 6. The identities at a finite cutoff, and why the remainder is a Jacobian

The identities of items 4 and 5 are statements about a measure, and every regulator replaces the measure by a limit, so a regulated theory obeys a deformed identity. The four regulators deform it in four ways — a modified Slavnov–Taylor identity with a cutoff term, a cutoff on invariants with the gauge dependence moved into Nielsen identities, a deformed symmetry exact for a nilpotent non-derivation, and the gradient flow, where the ordinary identity survives because the diffusion is gauge covariant. The first three share one diagnosis: the remainder is not symmetry breaking but the **Jacobian** of the change of variables from ultraviolet to infrared fields. It vanishes when the regulator is removed, which is exactly what an anomaly does not do, and that gives the rule which is this section's practical yield: a non-vanishing remainder at finite cutoff is checked for being a Jacobian before it is called an anomaly.

## What the Article Does Not Claim

- It does not claim the identities hold unconditionally: every one rests on the translation invariance (or symmetry invariance) of the measure, which the algebra cannot formulate, and the condition is stated rather than closed.
- It does not supply the measure, the space of field configurations, the regulator, or any empirical content.
- It does not produce the anomaly's coefficient: it locates the object — the Jacobian on the module — whose measure failure carries it.
- It does not rebuild the total-derivative argument, the contact terms, the axial anomaly or the Slavnov–Taylor identities: these are imported standard field theory.

## Five-Sentence Summary

1. The integral of a total derivative in field space vanishes when the measure is translation invariant, and that single fact generates both families of quantum identities.
2. Setting the inserted functional to one and then to a product of fields gives the quantum equation of motion and the hierarchy with its contact terms.
3. The central kinetic operator supplies the scalar equation, the chirality-off-diagonal mass supplies the mixing in the fermionic hierarchy, and the connection supplies the Yang–Mills statement.
4. The algebra's canonical symmetry is the central phase, whose generator is $i$ and whose conserved current lies in $\mathbb{B}_{\Phi}$, with the abelian Ward identity $Z_{1}=Z_{2}$ as its standard face.
5. The axial identity acquires the topological anomaly because the fermionic measure is not invariant, and the non-abelian family closes because BRST is nilpotent — and at a finite cutoff every such identity is deformed, with the remainder a Jacobian of a change of variables and not a symmetry breaking.

## One-Sentence Version

Both the Schwinger–Dyson equations and the Ward–Takahashi identities are the same total-derivative identity under an assumed measure invariance, which the biquaternion algebra supplies in its module gradient, central kinetic operator and central-phase symmetry but cannot supply in the measure itself — which is why the axial anomaly appears.

## What This Simplification Omits

- The introduction's inventory of fragments already in the corpus, the open questions on an algebraic measure and on contact terms and the sector split, the summary, the summary of notation, and the further reading.

Kept: the working identity with its three terms and the premise discussion; the quantum equation of motion and the full contact-term hierarchy; the master equation with the sign remark and the finite-dimensional check ($0.322647$, $-0.484316$, $0.906239$); the scalar, Yang–Mills and fermionic specialisations with both chirality relations; the general Ward derivation with the local form and the angle; the central phase with the generator, the current, the Noether identity and the Ward identity; the abelian $Z_{1}=Z_{2}$; the axial identity with $g^{2}/16\pi^{2}\langle F\tilde F\rangle$; the Slavnov–Taylor family with $s^{2}=0$; and the deformed identities at a finite cutoff with the Jacobian rule.
