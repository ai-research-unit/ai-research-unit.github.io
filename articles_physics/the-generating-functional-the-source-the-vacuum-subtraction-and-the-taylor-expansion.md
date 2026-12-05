# __The Generating Functional: The Source, the Vacuum Subtraction and the Taylor Expansion__

----> <a href="../articles_physics_simplified/the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The object.** The generating functional is the field integral with a source added to the action,
$$
Z[\tilde J_{\Phi}]=\int\mathcal{D}\tilde\Xi\;\exp\big(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\big),
\qquad
\theta_{\mathrm{act}}:=\frac{2\pi\,\mathrm{Re}\,S[\tilde\Xi]}{h},
\qquad
\theta_{\mathrm{src}}:=\frac{2\pi\langle\tilde J_{\Phi},\tilde\Xi\rangle}{h},
$$
with $\langle\cdot,\cdot\rangle$ the real bilinear form of [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html), $\langle\tilde Q,\tilde Q_1\rangle=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde Q_1)$. The integral is that article's; what this article states is the object it becomes once the source is taken seriously — the three operations the corpus performs with $Z$ and had never written, and the two numbers the operations produce.

**Why the article is needed.** $Z$ is defined in the integral article and evaluated there and in the three path-integral articles, and it is a *bookkeeping device* everywhere it appears: [The Generating Functional and the Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html) opens by calling it "the generating functional $Z[\tilde J_{\Phi}]$ of the previous article", and its own subject is the logarithm and the transform. The consequence is a chain whose first link is stated only in passing. No article in the corpus writes $Z[0]$ as a named object; none writes the division by it; none expands $Z$ or $W$ in the source; none distinguishes what the division removes from what the logarithm removes. This article is that gap, filled once, in the general case.

**The five statements**, in the order the article argues them.

- **The source is an external probe and not a field.** It is the only way to ask what the vacuum does under a displacement, and the derivative with respect to it is the only definition of a correlator that does not presuppose one.
- **$Z[0]$ is the vacuum amplitude, and it is the third sense of *vacuum*** the corpus carries: the algebraic idempotent, the Fock vector, and this number, are one object at three levels.
- **The correlators are $Z^{-1}[0]$ times the source-derivatives**, and the division removes the diagrams with a component carrying no external point — a combinatorial identity and not a convention.
- **The Taylor expansion in the source** closes for the free theory and is the sum over $J$-insertions for the interacting one; the symmetry factor of a diagram is a property of the diagram *with its external points marked*, and this is what the $n!$ of the expansion counts.
- **All against connected** is the exponential formula, $Z=\exp(\frac{2\pi i}{h}W)$, and the logarithm is what removes the second kind of disconnected piece, which the division does not touch.

The division and the logarithm are two different removals, and the corpus's habit of writing "the connected correlator" while dividing by $Z[0]$ conceals that. §*The Correlator and the Division by $Z[0]$* and §*The Taylor Expansion of $Z$ and of $W$* separate them; the finite-dimensional check exhibits a case where the division has been performed and the disconnected product is still there.

**What the algebra contributes and what it does not.** The integral, the measure, the Gaussian evaluation and the Grassmann source are standard and are cited and not repeated: the measure is the integral article's, the per-carrier Gaussians are the three path-integral articles', and the odd source — its parity and its degree-two termination — is [The Fermionic Path Integral](the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form.html)'s §*Sources*. What the algebra supplies is that the source, the field and the classical field all live in the same module, so a derivative with respect to the source is a module element and a correlator takes values in the module's tensor powers; that the real form makes both angles real; and that a central kinetic operator factorises every functional rung over the two sectors, which §*The Sector Split* states with its condition.

## The Source as an External Probe

**A source is not a field.** The term $\langle\tilde J_{\Phi},\tilde\Xi\rangle$ is added to the exponent and nothing is added to the measure: $\mathcal{D}\tilde\Xi$ is unchanged, the integration is still over the field alone, and $\tilde J_{\Phi}$ is a fixed module-valued function of position that does not fluctuate. A dynamical source would be a second field, integrated over, and the object would no longer be a generating functional but the partition function of a two-field theory. The line is crossed by exactly one construction in the corpus — the closed-time-path doubling of [The Closed-Time-Path Action](the-closed-time-path-action-one-action-on-two-branches.html), where what is doubled is the *history* and not the source — and it is not crossed here.

**What a source asks.** Without a source the integral returns one number, the amplitude of nothing happening. With a source the integral returns a functional, and a functional can be differentiated. The physical reading of the first derivative is a displacement: the source tilts the weight in the direction of $\tilde J_{\Phi}$, and the derivative of the amplitude with respect to the tilt is the field's response to it. This is the precise sense in which $Z$ answers a question and $Z$ at $\tilde J=0$ answers none: the number is the answer to "what is the amplitude of the vacuum", and the functional is the answer to "what does the vacuum do when pushed".

**Why the derivative and not a definition.** One could *define* the two-point function as the inverse of the kinetic operator, and at tree level that agrees with everything. The definition fails at the first interaction, because the object that replaces the inverse is not known before the theory is solved. The source-derivative does not have that defect: it defines the correlator for the interacting theory in the same words as for the free one, and the free case is then a computation rather than a definition. **This is the reason the source is in the chain at all**, and it is the reason the second rung of [The Chain After the Action](the-chain-after-the-action-from-the-integral-to-the-cross-section.html) is $Z$ and not $G_n$: the correlator is *defined* by the functional, so the functional has to come first.

**The source is module-valued, and this is the algebra's first contribution.** $\tilde J_{\Phi}$ has the carrier's type: for the central scalar column it is a general element of $\mathbb{B}_\Phi$, for a vector carrier a vector of the algebra, and at a rung with an internal index it carries that index as well. The consequence is that the first derivative is a module element and not a number,
$$
\frac{\delta Z}{\delta\tilde J_{\Phi}(x)}\;\in\;\mathbb{B}_{\Phi},
$$
and the $n$-th derivative is a section of $\tilde\Xi^{\otimes n}$. A correlator is therefore not a scalar function of $n$ points but a module-valued one, and every later rung — the contraction, the propagator, the vertex — inherits the type. A treatment that writes $G_n(x_1,\ldots,x_n)$ as a scalar has silently chosen the scalar column and cannot say what changes for the vector or matrix columns.

**The source's angle.** $\theta_{\mathrm{src}}=2\pi\langle\tilde J_{\Phi},\tilde\Xi\rangle/h$ is real because the bilinear form is real, and it is dimensionless because $h$ carries the action's dimension. Both of the exponent's angles are therefore real and dimensionless and both are divided by the same $h$; there is no second constant. This is the convention the whole second half is written in, and it is stated here once because it is the one place a factor of $2\pi$ can enter a result that never had one. In particular there is no $\frac{h}{2\pi}$ in any display of this article: the corpus's quantum is $\frac{h}{2\pi}$, it appears as a single factor, and $\frac{h}{2\pi}$ and $h$ are related by the one identity $\frac{h}{2\pi}=\frac{h}{2\pi}$ that the corpus never needs to write.

## $Z[0]$ and the Third Sense of the Vacuum

**The number.** At $\tilde J_{\Phi}=0$ the functional becomes
$$
Z[0]=\int\mathcal{D}\tilde\Xi\;\exp\big(i\theta_{\mathrm{act}}\big),
$$
the amplitude for the field to do anything at all and return to nothing. For the free theory with central kinetic operator it is the inverse square root of the determinant on the field's eight real dimensions, so a central operator contributes the per-mode power $W_{\mathrm{kinetic}}^{-4}$ — the exponent that the integral article derives from the eight dimensions and the factor $\tfrac12$. In the finite-dimensional instance below, $Z[0]=(2\pi)^{3/2}(\det K)^{-1/2}=9.2467$ for $\det K=2.901$.

**It is not one, and it is not zero.** $Z[0]$ diverges in the continuum limit and is finite only after the regulator, so it is not a number a theory predicts; it is the normalisation of every other number. Setting $Z[0]=1$ is a *choice*, legitimate and universal, and the article says so where it does it: the choice removes a constant from every display and changes no physics, because every physical quantity is a ratio in which it cancels. The distinction matters because the two errors are opposite and both are common: writing $Z[0]=1$ as though it were a result, and writing $Z[0]=0$ because "the vacuum has no amplitude". The first is a convention that must be declared; the second is false, and is what the next paragraph is about.

**Three levels of one object.** The corpus carries three statements that call something *the vacuum*, and they are not three objects.

*The algebra.* [The Biquaternion Vacuum as a Minimal Idempotent](the-biquaternion-vacuum-as-a-minimal-idempotent.html) exhibits the vacuum as a minimal idempotent of $\mathbb{B}_{\Psi}$ — a zero divisor $\varepsilon$ with $\varepsilon^{2}=\varepsilon$, whose minimal left ideal is the one-particle module. This is the vacuum as an algebraic object: a projection, a sector, a splitting of the algebra into the ideal it annihilates and the ideal it spans.

*The representation.* [Fock Space and Creation/Annihilation Operators](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html) exhibits the vacuum as the Fock vector $|0\rangle$ that the creators annihilate, the lowest rung of the ladder built on that module. This is the vacuum as a vector in a representation: the same idempotent, now acting on a space.

*The amplitude.* $Z[0]$ is the vacuum as a number: the weight of the field configuration that returns to the vacuum, summed over all of them. It is the third level of the same object, and it is the level the normalisation uses.

**Why the three are one.** The idempotent fixes which ideal is the one-particle space; the Fock vector is the image of that ideal under the representation the promotion constructs; and $Z[0]$ is the modulus of the amplitude for the field to stay in that ideal. Moving from one to the next is moving along the promotion, not changing the subject: the algebra gives the projection, the promotion gives the module, and the integral gives the weight. **The statement is not that the three are equal** — a projection is not a vector and a vector is not a number — **but that they are one object read at the three levels the corpus's chain passes through**, and that a fourth reading is not available.

**What is not a fourth sense.** The field configuration $\tilde\Xi_{\mathrm{cl}}$ that extremises the effective action is sometimes called "the vacuum", and it is not a fourth thing: it is the *chart* in which the same three levels are written, the module element whose value at the minimum is the idempotent's representative. [The Biquaternion Vacuum as a Minimal Idempotent](the-biquaternion-vacuum-as-a-minimal-idempotent.html) records the caveat that has to be kept: the field's own vacuum need not be a normalisable idempotent, and at the rungs where the potential's minimum is not on the idempotent manifold the identification is with the manifold of normalizable states and not with the idempotents themselves. The three levels are the algebra's, the representation's and the amplitude's; the configuration is where they are read, and it is not a fourth level.

## The Correlator and the Division by $Z[0]$

**The definition.** With the source's angle as above, one derivative of $Z$ brings down $i\frac{2\pi}{h}\tilde\Xi$, so the $n$-th derivative brings down $n$ fields and $n$ factors, and the correlator is
$$
G_n(\tilde J_{\Phi};x_1,\ldots,x_n)=\Big(-i\frac{h}{2\pi}\Big)^{n}\frac{1}{Z[0]}\,
\frac{\delta^{n}Z[\tilde J_{\Phi}]}{\delta\tilde J_{\Phi}(x_1)\cdots\delta\tilde J_{\Phi}(x_n)} ,
$$
a section of $\tilde\Xi^{\otimes n}$. At $\tilde J_{\Phi}=0$ it is the vacuum expectation of the time-ordered product of $n$ fields; at $\tilde J_{\Phi}\ne0$ it is the same object in the presence of the source, and the subscript says which. Both are used and neither is the default: the corpus's convention is that an unmarked $G_n$ is at $\tilde J_{\Phi}=0$, and the article says so once here rather than at every occurrence.

The factor $(-i\frac{h}{2\pi})^{n}$ is the entire content of "the derivative generates the correlator" and it is easy to lose: the derivative produces $\big(i\frac{2\pi}{h}\big)^{n}$, and multiplying by $(-i\frac{h}{2\pi})^{n}$ removes it. With $\frac{h}{2\pi}=1$ — the convention in which the action is measured in units of the quantum — the display reduces to $G_n=(-i)^{n}Z^{-1}[0]\,\delta^{n}Z/\delta\tilde J^{n}$, which is the form in which the identity is usually quoted; the article keeps the factor because the corpus keeps it, and because a display that drops it and a display that keeps it cannot be mixed inside one derivation.

**What the division removes.** Write the integral as a sum over diagrams. A diagram either carries at least one external point — at least one of its legs ends at one of the $n$ derivatives — or it does not. The ones that do not are the *vacuum bubbles*: closed pieces with no leg to any source. They factor out of the sum, because a closed piece is independent of the external points, and what factors out is exactly $Z[0]$:
$$
Z[\tilde J_{\Phi}]=Z[0]\times\Big(1+\text{the diagrams with at least one external point}\Big).
$$
The division by $Z[0]$ is therefore not a convention about units. It is the statement that the sum over diagrams splits into a closed part and an open part, and that a correlator is the open part. **The identity is combinatorial**: the number of diagrams with no external point equals the number with one, multiplied by the closed piece, for every diagram that has one, and the multiplication is the product of the closed piece with the rest.

**A two-vertex count.** The smallest case in which the mechanism is visible is a $\frac{\lambda}{4!}\phi^{4}$ interaction and one vertex, and it is worth counting because the two symmetry factors that appear are different and both are needed below.

*The closed diagram* is the vertex with its four legs contracted into two self-loops — the figure-eight. The four vertex fields pair among themselves in $3$ ways, so the count is $3$, and with the coupling's $1/4!$ the diagram's symmetry factor is $\frac{3}{24}=\frac{1}{8}$. Its value is $\frac{1}{8}\lambda\big(\frac{1}{K}\big)^{2}$ in the zero-dimensional notation of §*The Taylor Expansion of $Z$ and of $W$*.

*The open diagram* is the same vertex with two legs contracted into one self-loop and two contracted with external points — the tadpole on a line. Of the four vertex fields, two are chosen for the external points ($6$ ways), the remaining two pair among themselves ($1$ way), and the two chosen attach to the two labelled external points ($2$ ways): $12$ contractions, and with $1/4!$ the symmetry factor is $\frac{12}{24}=\frac{1}{2}$. Its value is $\frac{1}{2}\lambda\big(\frac{1}{K}\big)^{3}$, which is exactly the $-\frac{\lambda}{2K^{3}}$ that the exact expansion below produces for $\langle\phi^{2}\rangle$.

The two symmetry factors differ by four, and the four is what the external points contribute: for each of the closed diagram's three pairings there are four marked contractions, because the pairing has two pairs and either of them may be the one cut open, and the two marks may sit on the two exposed legs in either order — $3\times2\times2=12$, and $12/3=4$. **The rule the pair illustrates is the one the next section needs**: a symmetry factor is a property of the diagram *with its external points marked*, and there is no separate rule for "insertions". A diagram written with $n$ marked points and the same diagram written in $W$'s coefficients differ only by the $n!$ that the expansion's $\frac{1}{n!}$ supplies.

## The Taylor Expansion of $Z$ and of $W$

**The expansion in the source.** $Z$ is analytic in $\tilde J_{\Phi}$ about $\tilde J_{\Phi}=0$ for any theory whose integral converges, and its Taylor coefficients are the correlators:
$$
Z[\tilde J_{\Phi}]=Z[0]\sum_{n=0}^{\infty}\frac{1}{n!}\int d^{4}x_1\cdots d^{4}x_n\;
\big\langle \tilde\Xi(x_1)\cdots\tilde\Xi(x_n)\big\rangle\,
\tilde J_{\Phi}(x_1)\cdots\tilde J_{\Phi}(x_n),
$$
where the bracket is the full correlator $G_n(0)$ and the product of sources is the $\otimes$-product contracted with the module indices. The $\frac{1}{n!}$ is the Taylor coefficient and not a convention; it is the number the next paragraph is about.

**What the free case does.** For a Gaussian integral the series terminates in the sense that every coefficient is explicit: $G_{2m}$ is the sum over pairings of the $2m$ points of the products of the propagator $W_{\mathrm{kinetic}}^{-1}$, and $G_{2m+1}=0$. That is Wick's theorem, and it is [The Wick Theorem](the-wick-theorem-in-biquaternionic-form.html)'s statement; here it has one consequence only: **the free generating functional closes**, $Z_{0}[\tilde J_{\Phi}]=Z[0]\exp\big(\frac{1}{2}\langle\tilde J_{\Phi},W_{\mathrm{kinetic}}^{-1}\tilde J_{\Phi}\rangle\big)$ up to the factor of $i\frac{2\pi}{h}$ that the angle carries, which is the Gaussian of the integral article read as a statement about the source. The exponent is quadratic in the source and the series has one term, and this is the reason the free theory is a solved theory rather than an approximation to one.

**What the interacting case does.** With an interaction $S_{\mathrm{int}}$ the expansion is a sum over powers of the coupling, and at each order the coefficients are sums over diagrams. Two books keep the count straight and they differ in what they count:

*$Z$ counts with marked points.* $\delta^{n}Z/\delta\tilde J^{n}$ carries $n$ derivatives, and the $n$ points they create are distinguishable — one at $x_1$, one at $x_2$ — so a diagram with $n$ external points is counted once for each assignment of the points to the legs. This is why the coefficient of $\frac{1}{n!}$ in $Z$'s expansion is the full correlator and not a symmetrised average.

*$W$ counts without them.* $W$'s Taylor coefficients are the connected correlators, and the $\frac{1}{n!}$ there is generated by the exponential formula rather than by Taylor's theorem. A connected diagram's contribution to $G_n$ and to $W^{(n)}$ is the same number, and the difference between the two series is entirely the disconnected terms — which is the next section.

**The symmetry factor, stated once.** The value of a diagram is $\frac{1}{S}$ times the product of its vertices and propagators and the integral over its loop momenta, where $S$ is the order of the group of automorphisms of the diagram *with its external points held fixed and labelled*. Two facts follow, and they are the whole of the counting.

- **External points are labelled and are not divided.** A diagram whose two external legs attach to the same vertex is not multiplied by $\frac{1}{2}$ for the exchange of the external points, because the exchange is a different contraction and the two are counted separately. The tadpole's $\frac{1}{2}$ above comes from the self-loop's exchange and from nothing else; the two external attachments contributed a factor $2$ and not $\frac12$.
- **Internal lines are divided by their exchanges.** The figure-eight's $\frac18$ is $\frac{1}{4!}$ times the three pairings, and the three is the number of ways the four legs pair — the automorphisms of the closed diagram. Opening two of the legs into external points divides the automorphism group by the pairings that the opening destroyed, and multiplies the count by the ways the two marks can sit on the two open legs.

**An exact table.** The one-dimensional version — a single point, so the "integral" is an ordinary Gaussian and every coefficient is a number — is the check the statements above need, because it can be done exactly and it exhibits the division and the failure of connectedness in one place. With $\int d\phi\,\exp\big(-\frac{1}{2}K\phi^{2}-\frac{\lambda}{4!}\phi^{4}\big)$ and moments $\langle\phi^{2m}\rangle_{0}=\frac{(2m-1)!!}{K^{m}}$ of the unperturbed Gaussian, expansion to first order in $\lambda$ gives

| quantity | exact value | diagram |
|---|---|---|
| $\langle\phi^{2}\rangle$ | $\dfrac{1}{K}-\dfrac{\lambda}{2K^{3}}$ | the propagator with one tadpole, symmetry factor $\frac12$ |
| $\langle\phi^{4}\rangle$ | $\dfrac{3}{K^{2}}-\dfrac{4\lambda}{K^{4}}$ | the $\frac{3}{K^{2}}$ free pairings plus one vertex and one tadpole |
| $\langle\phi^{4}\rangle_{c}$ | $-\dfrac{\lambda}{K^{4}}$ | one vertex, four external legs, symmetry factor $1$ |
| $3\langle\phi^{2}\rangle^{2}$ | $\dfrac{3}{K^{2}}-\dfrac{3\lambda}{K^{4}}$ | the two disconnected propagators, corrected |

and the four rows close: $-\frac{\lambda}{K^{4}}+\frac{3}{K^{2}}-\frac{3\lambda}{K^{4}}=\frac{3}{K^{2}}-\frac{4\lambda}{K^{4}}$. **The third row is the connected four-point and the second is the full one**, and the difference is the fourth row. Now note what this says about the division: these are already divided by $Z[0]$ — the moments are ratios — and the disconnected piece is still present. The division removed the closed pieces and nothing else.

## Connected and All: The Exponential Formula

**The statement.** The logarithm of the generating functional is the connected generating functional,
$$
W[\tilde J_{\Phi}]=-i\frac{h}{2\pi}\log Z[\tilde J_{\Phi}],
\qquad\text{equivalently}\qquad
Z[\tilde J_{\Phi}]=\exp\Big(\frac{2\pi i}{h}W[\tilde J_{\Phi}]\Big),
$$
and its Taylor coefficients are the connected correlators. The factor $-i\frac{h}{2\pi}$ is what makes $W$ carry the action's dimension and its source-derivative a field; a display that writes $W=\log Z$ is this relation with the unit of action set to one, which is legitimate and is what the effective-action article does, and the two must not be mixed in one derivation.

**Why the logarithm and not the division.** A correlator's diagrams split into connected components, and each component carries some of the $n$ external points. The number of ways to split $n$ points into groups is the multinomial coefficient, and a sum over diagrams whose count factorises over the groups is the exponential of a sum over the groups. The logarithm inverts the exponential, so $W$'s coefficients are the counts of the components. **The division by $Z[0]$ removes the components with no external point; the logarithm removes the products of components that each have some.** The first is a normalisation; the second is a change of bookkeeping. Neither implies the other, and a correlator written with $Z^{-1}[0]$ is not a connected correlator — the table above is the counter-example, since $\langle\phi^{4}\rangle$ is divided by $Z[0]$ and is not connected.

**The finite-dimensional check.** The two identities of the logarithm and the transform are checked on the same $3\times3$ instance the effective-action article uses, and the check is worth reproducing because it separates the two removals numerically. With
$$
K=\begin{pmatrix}2&0.3&0\\0.3&1.4&0.2\\0&0.2&1.1\end{pmatrix},
\qquad J=(0.5,-0.4,0.9),
$$
the Gaussian is $Z[J]=Z[0]\exp\big(\frac{1}{2}J^{\mathsf T}K^{-1}J\big)$, with $Z[0]=(2\pi)^{3/2}(\det K)^{-1/2}$ and $\det K=2.901$. Then

- the classical field — the one-point function — is $\xi=K^{-1}J=(0.322647,-0.484316,0.906239)$;
- the connected functional is $W=\frac{1}{2}J^{\mathsf T}K^{-1}J=0.58533264$;
- the second derivative of $\log Z$ is $K^{-1}$, the propagator;
- the second derivative of $Z$ divided by $Z$ is $K^{-1}+\xi\xi^{\mathsf T}$, whose second term is the product of two one-point functions — the disconnected piece, present at $J\ne0$ and absent at $J=0$, numerically $0.104101$, $-0.156263$, $0.292396$ in the first row.

The last line is the whole of the distinction in one equation: **at $J=0$ the two second derivatives coincide and the correlator is the propagator; at $J\ne0$ they differ by exactly the disconnected product.** The corpus's statement that "the two-point function is the propagator" is therefore a statement at $\tilde J_{\Phi}=0$, and the article states it with that qualification.

**The Legendre identity.** $W$'s transform is the effective action,
$$
\Gamma[\tilde\Xi_{\mathrm{cl}}]=\langle\tilde J_{\Phi},\tilde\Xi_{\mathrm{cl}}\rangle-W[\tilde J_{\Phi}],
\qquad
\tilde\Xi_{\mathrm{cl}}=\frac{\delta W}{\delta\tilde J_{\Phi}},
\qquad
\frac{\delta\Gamma}{\delta\tilde\Xi_{\mathrm{cl}}}=\tilde J_{\Phi},
$$
and on the same instance $W+\Gamma=2W=1.17066529=J^{\mathsf T}\xi$, since the quadratic case has $W=\Gamma$. The inverse-Hessian relation $\Gamma^{(2)}W^{(2)}=I$ holds because $W^{(2)}=K^{-1}$ and $\Gamma^{(2)}=K$. **The chain leaves this article at $\Gamma$**: what $\Gamma$ does with the connected correlators — the 1PI set, the loop expansion, the effective potential — is [The Generating Functional and the Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html)'s, and the article hands the object over rather than developing it.

## The Sector Split

**What factorises, and under what condition.** The source has two sector components, $\tilde J_{\Phi}=J_-+J_+$, exactly as the field does, and the bilinear form is block-diagonal in them. For the free theory the kinetic operator is central, it preserves each sector, and the Gaussian factorises:
$$
Z_{0}[\tilde J_{\Phi}]=Z_-[J_-]\,Z_+[J_+] ,
\qquad
W[\tilde J_{\Phi}]=W_-[J_-]+W_+[J_+] ,
\qquad
\Gamma[\tilde\Xi_{\mathrm{cl}}]=\Gamma_-[\tilde\Xi_{\mathrm{cl},-}]+\Gamma_+[\tilde\Xi_{\mathrm{cl},+}] ,
$$
the last because the Legendre transform of a sum of independent functionals is the sum of the transforms. This is unconditional for the quadratic part, and it is the algebra's second contribution to the article: a generic treatment has no sectors to factorise over and must say nothing here.

**The condition for the interacting case.** The full $Z$ factorises exactly when the density's interaction is a sum of one term per sector, $S_{\mathrm{int}}=S_{\mathrm{int},-}+S_{\mathrm{int},+}$, because only then does the exponential of the sum split into a product. When the interaction couples the sectors — a quartic that pairs a $\mathbb{B}_\Phi$ leg with a $\mathbb{B}_\Psi$ leg, which the corpus's own densities do at the rungs where the two sectors meet — only the quadratic part factorises and the interacting functional does not. **The article states the condition rather than the conclusion**, because the conclusion without the condition is the error the corpus is most exposed to: it has written "the sectors are independent" in the free case and meant it, and at the interacting rungs the independence is a property of the kinetic term and not of the theory.

**What the split is worth.** For every rung that is a functional of the field, the split reduces a computation to two independent ones. It buys nothing for the amplitude, where an external state is labelled by its spin and the spin label is not a sector label; that is [The Chain After the Action](the-chain-after-the-action-from-the-integral-to-the-cross-section.html)'s second corpus-specific row and it is stated there. The article's share is the functional half: $Z$, $W$, $\Gamma$ and the 1PI set all factorise, and the condition under which they do is the density's.

## What Is Established and What Is Interpretation

**Established.** The identity $G_n=(-i\frac{h}{2\pi})^{n}Z^{-1}[0]\delta^{n}Z/\delta\tilde J^{n}$ and the values it produces on the finite-dimensional instance; the factorisation of the free functional over the sectors and of the interacting one under the stated condition; the exponential formula and the Legendre identity, both checked exactly; the three-level identification of the vacuum as a statement about the corpus's chain and not as a new claim.

**Standard, transcribed.** The analyticity of $Z$ in the source, the perturbative expansion in the coupling, the diagrammatic counting, the symmetry-factor rule, and the identification of $Z[0]$ with the vacuum-to-vacuum amplitude. None of these is derived here; the article states them so that the chain's second rung has a written content and not a citation only.

**Interpretation.** The reading of the source as a displacement, and the reading of $Z[0]$ as "the amplitude of the vacuum" rather than as a normalisation constant. Both are defensible and both are readings: the mathematics needs the source to be a parameter and the number to be a constant, and the physical language is what the article adds.

## Summary

The generating functional is the field integral with an external, non-dynamical source, and its first derivative is the only definition of a correlator that survives the first interaction. $Z[0]$ is the vacuum's third level — the amplitude of the idempotent whose projection the algebra supplies and whose Fock vector the promotion constructs — and the division by it removes exactly the diagrams with a component carrying no external point, which is a combinatorial identity. The Taylor expansion closes for the free theory and is a sum over marked diagrams for the interacting one; the symmetry factor belongs to the diagram with its external points held fixed, and the two-vertex count exhibits the ratio on one pair. The logarithm is a second and different removal, the one that leaves the connected part, and the $3\times3$ instance shows the division performed with the disconnected product still present. The sector split factorises every functional rung and does so unconditionally for the quadratic part and conditionally for the interaction.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde J_{\Phi}$ | the source: external, non-dynamical, module-valued |
| $\theta_{\mathrm{act}},\theta_{\mathrm{src}}$ | the action's and the source's angles, both over $\frac{h}{2\pi}$ |
| $Z[\tilde J_{\Phi}]$ | the generating functional |
| $Z[0]$ | the vacuum amplitude, the normalisation of every correlator |
| $G_n$ | the $n$-point correlator, a section of $\tilde\Xi^{\otimes n}$ |
| $W[\tilde J_{\Phi}]$ | $-i\frac{h}{2\pi}\log Z$, the connected generating functional |
| $\tilde\Xi_{\mathrm{cl}}$ | $\delta W/\delta\tilde J_{\Phi}$, the classical field |
| $S$ | the order of a diagram's automorphism group, external points fixed |
| $K$ | the finite-dimensional kinetic matrix of the check |

## Further Reading

- [The Functional Integral in Biquaternionic Form](the-functional-integral-in-biquaternionic-form.html), for the measure that $Z$ presupposes.
- [The Functional Determinant in Biquaternionic Form](the-functional-determinant-in-biquaternionic-form.html), for $Z[0]$'s determinant in the continuum.
- [The Effective Action: The Legendre Transform, the 1PI Correlators and the Quantum Equation of Motion](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html), for the transform this article hands over.
- [The Chain After the Action: From the Integral to the Cross Section](the-chain-after-the-action-from-the-integral-to-the-cross-section.html), for where this rung sits.
