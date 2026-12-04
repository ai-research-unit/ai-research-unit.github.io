# __A Particular Case of the SMEFT Lagrangian: Dimension Four, the Coupling-Blind Tower, and Why the Truncation Comes First__

----> <a href="../articles_physics_simplified/a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** *Biquaternion Universe Particle Standard Model Force-Free* is a particular case of the SMEFT Lagrangian. The corpus has said the weaker thing about **the free layer** until now: that it is a particular case of *the general display*, and that the display is *the census*. Both names are the corpus's own, and both leave the same gap — the display is not a theory with a name, it is the **dimension-four term** of one. A particular case of a truncation is a particular case of the theory only at that truncation order, and saying which order is the whole content of the sentence.

**The answer.**

$$
\boxed{\;\mathcal L_{\mathrm{SMEFT}}=\mathcal L^{(4)}+\sum_{d\ge5}\frac{C_i}{\Lambda^{d-4}}\mathcal O_i
\;\xrightarrow{\ p/\Lambda\to0\ }\;
\mathcal L^{(4)}
\;\xrightarrow{\ \text{de-gauging}\ }\;
\mathcal L_{\mathrm{free}}
\;\supset\;
\mathcal L_{\text{Force-Free}}\;}
$$

and the arrows are in that order because they have to be. The truncation is taken first, and it is not optional: the tower above dimension four does not vanish under de-gauging, and one class of its members diverges.

**The one-line statement.** The free layer is SMEFT at its leading order, de-gauged, and cut down to one field per spin — and each of those three operations is a statement about a different thing.

**Why this article exists.** Two errors are available to a reader of the two categories, and they are opposite. The first is to read *The Complete Lagrangian* as the Standard Model tout court, so that the nineteen parameters become a claim about the theory rather than about its leading term. The second is to read *Biquaternion Universe Particle Standard Model Force-Free* as a limit of that theory, so that the free layer inherits a tower it does not contain and a parameter count it does not have. The article exists to make the phrase "at dimension four" do visible work in both directions.

**What the article does.** It states what the SMEFT Lagrangian is and what part of it the display is (§*What the SMEFT Lagrangian Is*). It shows why the dimension label is a claim and not a bookkeeping habit (§*Why the Dimension Label Is Not Pedantry*). It places the free layer in the chain (§*The Free Layer at Dimension Four*). It proves that the tower is coupling-blind, and separates the tower the display's own fields generate from a tower written by hand (§*The Tower Is Coupling-Blind*). It draws the consequence for the order of the two operations (§*Why the Truncation Comes First*). It reads the seven Generalities articles of the category against the resulting chain (§*The Category's Own Articles, Placed*). And it lists what the reading does not change (§*What It Does Not Change*).

## What the SMEFT Lagrangian Is

One expression, one set of fields, and every operator those fields admit.

$$
\mathcal L_{\mathrm{SMEFT}}
=\underbrace{\mathcal L^{(4)}}_{\text{the census, }49\text{ rows}}
+\underbrace{\frac{C_5}{\Lambda}\mathcal O^{(5)}+\frac{1}{\Lambda^2}\sum_i C_i^{(6)}\mathcal O_i^{(6)}+\cdots}_{\text{the tower}}
$$

The three ingredients are fixed and only the third is new. The field content is the broken phase's: twelve gauge fields, one real scalar, twelve species in twenty-four chiral slots, as [*The Complete Lagrangian Density of the Standard Model*](the-complete-lagrangian-density-of-the-standard-model.html) enumerates them. The symmetry is what survives the vacuum, $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, together with the Lorentz group. The new ingredient is that no restriction is placed on the mass dimension of the operators built from those fields — every Lorentz scalar, invariant under the residual group, of any dimension, with a coefficient of its own.

The first term is the display, exactly. The census's four conditions are: a Lorentz scalar, invariant under the residual group, built from the broken-phase fields, and **of dimension at most four**. The fourth condition is the truncation, and with it the enumeration returns forty-seven invariant rows, two further Proca rows, fifty-three vertices, twenty folded row groups, eighteen constants — nineteen parameters with the vacuum angle — which is the content of *The Complete Lagrangian*. Remove the fourth condition and the same enumeration runs on for ever: one operator at dimension five, fifty-nine at dimension six in the standard one-generation count, and no last row.

So the relation between the two categories is a relation between a term and a series. The SMEFT category is the corpus's enumeration of SMEFT; *The Complete Lagrangian* is its leading term; and the statement "the theory has nineteen parameters" is a statement about that term and about nothing else.

## Why the Dimension Label Is Not Pedantry

Three objects have been called the theory, and they have three different parameter counts.

| Object | What it is | Parameters |
|---|---|---|
| $\mathcal L_{\mathrm{SMEFT}}$ | every operator the fields admit | $19$ plus $\Lambda$ plus the $C_i$, a countable infinity |
| $\mathcal L^{(4)}$ | the display, the census | $19$ |
| $\mathcal L_{\text{Force-Free}}$ | the free layer | $10$ |

The middle row is the one that is usually mis-stated, and the corpus is careful about it. *The Coefficients the List Carries* gives the trichotomy $10+1+8$: ten masses, one scale, eight dimensionless entries. That count is exact for the display and false for SMEFT, and both facts are needed — the first because the corpus's arithmetic depends on it, the second because SMEFT's whole purpose is to carry coefficients the display does not have.

The coupling constants of the display are themselves truncation artefacts, and this is the sharper point. $\Lambda$ appears in no row of the forty-nine and in none of the nineteen, which the derivative-cut article states as its headline: *the tower's scale is in none of the eight lines*. But the converse is also true and less often said: the tower's coefficients are not functions of the display's couplings. A general SMEFT has $C_{ll}$, $C_{H}$, $C_{6}$ and the rest as free numbers, measured or bounded, connected to the display's nineteen by nothing. So SMEFT is not the display plus corrections in the display's own parameters; it is the display plus a second parameter set, and the two sets do not overlap.

That is why the label has to be printed. A sentence of the form "the coupling runs to zero" or "the coefficient is small" means one thing at dimension four and another in the tower, and a category whose articles do not say which they mean leaves the reader to guess.

## The Free Layer at Dimension Four

The free layer is a particular case of the SMEFT Lagrangian at its leading order. Written as a chain, with each operation named:

$$
\mathcal L_{\mathrm{SMEFT}}
\xrightarrow[\text{remove the tower}]{\ p/\Lambda\to0\ }
\mathcal L^{(4)}
\xrightarrow[\text{change }19\to10]{\ \text{de-gauging}\ }
\mathcal L_{\mathrm{free}}
\xrightarrow[\text{reduce the multiplicity}]{\ \text{field-content truncation}\ }
\mathcal L_{\text{Force-Free}}
$$

The three operations are of three kinds, and that is the useful part of the display. The first *removes* a parameter set — $\Lambda$ and every $C_i$ — and it is an expansion, so its error is a power of $p/\Lambda$. The second *changes* the surviving set, from nineteen to ten, and it is a specialisation, so its "error" is the coefficient declared zero. The third changes no parameter's **kind** — every parameter on both sides is a mass — and only reduces their multiplicity, since the category states the free theory once per spin and not once per species. A chain in which each link is labelled by what it does to the parameter set cannot be misread, and the alternative — three unlabelled arrows — is what produced the two errors this article answers.

The last link is inclusion and not identity, and the reason is a field count. $\mathcal L_{\mathrm{free}}$ carries twelve vectors, twelve fermions and one real scalar, because de-gauging removes vertices and not multiplicities; the category carries one field per spin. So the chain's final relation is $\mathcal L_{\mathrm{free}}\supsetneq\mathcal L_{\text{Force-Free}}$, which is the relation [the de-gauging article](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html) states and this one uses rather than restates.

What "particular case" therefore means here, in one sentence. *Every equation of the force-free category is an Euler–Lagrange equation of the dimension-four SMEFT Lagrangian after de-gauging, restricted to the fields the category keeps.* The restriction selects terms from a sum; it changes no coefficient; and it is the only sense in which a four-field theory is a case of a fifty-eight-field one.

## The Tower Is Coupling-Blind

De-gauging acts on $g$, $g_{\mathrm Y}$, $y_f$ and $\varpi_{\mathrm{cpl}}$, and on nothing else. Those four are the whole of the ray's reach: it is a path in the space of the display's couplings, taken at $v\to\infty$ with the masses held. A tower coefficient $C_i$ is not a function of any of them. So the ray does not see the tower, and the tower's fate under de-gauging is decided by each operator's own structure and not by the limit.

Two behaviours, and neither is zero.

*The contact operators pass through untouched.* The four-fermion operator

$$
\mathcal O_{ll}=\tfrac12\bigl(\bar\ell\gamma_\mu\ell\bigr)\bigl(\bar\ell\gamma_\mu\ell\bigr),
\qquad
\frac{C_{ll}}{\Lambda^2}\,\mathcal O_{ll},
$$

contains no $g$, no $y_f$, no $v$ and no $H$. Its coefficient is what it is. Under the ray it is unchanged, and it is a **four-point vertex** — which is to say that a theory carrying it has a non-zero vertex count however the couplings are chosen. The free layer's vertex count is zero. A single contact operator is enough to show that de-gauging does not produce a free theory from a general SMEFT.

*The Higgs-multiplicity operators diverge.* The dimension-six operator $\mathcal O_6=(H^\dagger H)^3$ becomes, with $H^\dagger H=(v+h)^2/2$,

$$
\frac{C_6}{\Lambda^2}(H^\dagger H)^3
=\frac{C_6}{8\Lambda^2}(v+h)^6
\;\supset\;
\frac{C_6}{8\Lambda^2}\,h^6
+\frac{3C_6v}{4\Lambda^2}\,h^5
+\frac{15C_6v^2}{8\Lambda^2}\,h^4
+\frac{5C_6v^3}{2\Lambda^2}\,h^3 .
$$

The six-point vertex is untouched and every vertex below it grows. The $h^6$ coefficient carries no $v$; the $h^5$, $h^4$ and $h^3$ coefficients carry $v^1$, $v^2$ and $v^3$. So an operator of this class is not merely present in the limit — it is present at every order below six and unbounded in it at the low orders, and no reading of the ray as "the interactions switched off" survives contact with the $h^3$ term.

The gauge-field operators sit in the first class with a qualification worth stating. A dimension-six three-gluon operator built from \sum_{a}\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}$G_{a,\mu\nu}$ carries powers of $g_s$ through the field strength's definition, so its terms split: the pieces with $g_s^3$ die, the pieces with fewer die more slowly, and the piece with none — a higher-derivative Abelian term — survives. The tower is not uniformly coupling-blind; it is coupling-blind in its leading term in every case, which is enough.

## Why the Truncation Comes First

Two orders are available, and only one of them is a limit.

| Order | What is computed | Is it the free layer? |
|---|---|---|
| truncate, then de-gauge | $\mathcal L^{(4)}\big|_{\text{ray}}=\mathcal L_{\mathrm{free}}$ | yes, finite and vertex-free |
| de-gauge, then truncate | $\mathcal L^{(4)}\big|_{\text{ray}}$ plus the tower at every order | no, at any truncation order |

The second row is not a different answer; it is an undefined procedure. Truncating at dimension $D$ leaves the contact operators of every dimension up to $D$ in place, so the result has vertices for every finite $D$; and letting $D\to\infty$ leaves the Higgs-multiplicity class unbounded. There is no truncation order at which de-gauging first produces a free theory, which is a stronger statement than a failure to commute.

This is a third non-commutation, and it is the first of its kind in the corpus. [The Approximation Lattice](../articles_internal/archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html) carries two pairs of limits that do not commute — the loop cut against the velocity cut, which is the Thomas precession, and the derivative cut against the loop cut, which is the anomalous moment. Both pairs are **expansion against expansion**, and both disagreements are finite: a term is kept or dropped, and the difference is a computable number. **This one is expansion against specialisation**, and the disagreement is not a number: one order yields a theory and the other yields nothing. The lattice's two non-commutations are quantitative; this one is categorical.

So the derivative cut is a precondition of the de-gauging and not a neighbour of it. The composition table of [the de-gauging article](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html) records Case 6 as "the free $d\le4$ theory, with no contact term", which reads as a remark about one row; it is in fact the statement that Case 6 must be applied in every row. The category is written at leading order in $p/\Lambda$ before it is de-gauged, and the corpus's own sentence — that the derivative cut is "the corner this whole category is written in" — is therefore a statement about the whole category and not only about the corner.

One qualification keeps the claim honest. If the tower is not written by hand but *generated* by the display's own fields — integrated out, as Case 6 integrates out the $W$ to produce the Fermi operator — then its coefficients carry $g^2$ and vanish under the ray:

$$
\frac{G_F}{\sqrt2}=\frac{g^2}{8M_W^2}\ \longrightarrow\ 0
\qquad\text{at fixed }M_W .
$$

In that reading the two operations do commute, and the reason is that the tower has stopped being independent. A generated tower is a function of the display's parameters; a general tower is not. So the two readings must be kept apart rather than merged: SMEFT with a general tower, which no coupling limit reaches, and Case 6 with a generated one, which it does.

That distinction is the article's sharpest result, and it cuts both ways. The Fermi operator is the tower's archetype, and it is exactly the operator the free layer is defined by not containing. A category that kept its generated tower would contain the corner's characteristic result; a category that faced a general tower could not be reached by any coupling limit at all. The free layer escapes both by being a particular case at dimension four and by saying so.

## The Category's Own Articles, Placed

The seven Generalities articles are properties of $\mathcal L_{\mathrm{free}}$, and not one of them is a property of SMEFT. That is why they sit in this category and not in the one above, and the chain makes the reason visible.

| Article | What it is a property of |
|---|---|
| [Wave–Particle Duality and the Fourier Transform](wave-particle-duality-and-the-fourier-transform.html) | a quadratic free action, whose symbol is the dispersion law |
| [The Differentiable Field](the-differentiable-field-one-primary-equation-and-the-linear-sector.html) | the dictionary that reads the free terms as biquaternion elements |
| [The Three Wavenumbers](the-three-wavenumbers-of-a-particle.html) | the dispersion laws of the four free equations, in one rule $k=p\frac{2\pi}{h}$ |
| [The Biquaternion D'Alembertian](the-biquaternion-dalembertian-and-its-greens-functions.html) | the propagators, which are the inverses of those symbols |
| [Helicity](helicity-in-biquaternionic-form.html) | the little group of a free field, and the massless limit that enlarges it |
| [Conformal Invariance](conformal-invariance-and-the-massless-limit-in-biquaternionic-form.html) | the massless limit of the four free terms, where the trace vanishes |
| [The Symmetry Group $\mathrm{SU}(1)$](the-symmetry-group-su1-of-the-force-free-case.html) | the gauged group at zero generators, which is the absence of a vertex read as a group |

Every row of the table depends on the vertex count being zero, and no row depends on a parameter of the tower. Helicity's little Group enlarges at $m=0$ because no mass term survives; conformal invariance returns because no mass term survives; $\mathrm{SU}(1)$ is trivial because no generator is gauged. Three of the seven are consequences of the same absence, which is what a free layer is, and none of them could be stated of $\mathcal L_{\mathrm{SMEFT}}$, whose tower supplies a vertex at every dimension and whose mass terms are held.

The table also answers a question the category raises by keeping silent. Its Generalities section looks like a list of independent topics — a transform, a dictionary, three wave numbers, a Green's function, a helicity, a conformal group, a trivial group. It is one topic in seven readings: the properties a quadratic Lagrangian has when nothing couples to it. The chain supplies the sentence the list was missing.

## What It Does Not Change

The de-gauging article's arithmetic is untouched, because all of it is at dimension four. $49\to29$ rows, $53\to0$ vertices, $20\to10$ folded rows, $5\to4$ spin blocks, $19\to10$ parameters: every one of those counts is taken on the display, and the display is $\mathcal L^{(4)}$. Naming the general case does not move a number.

**The lattice is untouched.** Six coordinates, eight corners, two non-commutations: the sixth coordinate *is* the derivative cut, so the lattice already contained the operation whose priority this article establishes. What is new is not a coordinate but an ordering constraint between a coordinate and a specialisation, and the lattice's own arithmetic is indifferent to it.

The free layer's content is untouched. The polar forms, the momentum-space forms, the free fluids and the $\mathrm{SU}(1)$ reading are rewritings of the free equations, and the chain says where those equations come from without saying anything about how they are then written.

What changes is one sentence in three places. The de-gauging article now says that its general case is the leading term of the SMEFT Lagrangian; the category's introduction now says that it is a particular case at that order; and the reader who asks "particular case of what" is given a name, an order and a chain instead of a synonym.

## Checks

1. The display is $\mathcal L^{(4)}$. No $\Lambda$, no higher-dimension operator, and the census's fourth condition written down as a condition.
2. The counts. $47$ invariant rows plus $2$ Proca rows is $49$; $18$ constants plus the vacuum angle is $19$; the trichotomy is $10+1+8$.
3. The tower's count. $19$ plus $\Lambda$ plus the $C_i$, which is a countable infinity and not $19$.
4. A contact operator survives. $\mathcal O_{ll}$ has no $g$, no $y_f$ and no $v$, so the ray leaves it and its four-point vertex in place.
5. A Higgs operator diverges. $\mathcal O_6$ gives $h^6$ with coefficient $C_6/8\Lambda^2$ and $h^3$ with $5C_6v^3/2\Lambda^2$, which is unbounded as $v\to\infty$.
6. The order. Truncate-then-de-gauge is finite and vertex-free; de-gauge-then-truncate has vertices at every order and is unbounded in the limit.
7. The generated tower. $G_F/\sqrt2=g^2/8M_W^2\to0$ at fixed $M_W$, so a tower generated by the display's own fields does vanish — and that is the case in which the two operations commute.
8. The chain's arithmetic. The first arrow removes the tower's parameters, the second takes $19\to10$, the third changes no parameter's kind and only reduces the multiplicity to one per spin.
9. The inclusion. $\mathcal L_{\mathrm{free}}$ has twelve vectors and twelve fermions, the category has one of each spin, so the last relation is $\supsetneq$.
10. The Generalities. Seven articles, all properties of a quadratic action with no vertex; none is a property of the tower.

## Summary

The SMEFT Lagrangian is $\mathcal L^{(4)}$ plus a tower, and its parameters are nineteen plus $\Lambda$ plus every $C_i$. *The Complete Lagrangian* is the first term, and the corpus's own fourth census condition is the truncation that produces it. So *Biquaternion Universe Particle Standard Model Force-Free* is a particular case of the SMEFT Lagrangian at its leading order: the tower is removed, the nineteen are de-gauged to ten, and the field content is cut to one field per spin.

The order of those operations is forced. De-gauging acts on four couplings and on nothing else, so a tower written by hand is invisible to it: the contact operators keep their vertices and the Higgs-multiplicity operators diverge. Only a tower generated by the display's own fields carries $g^2$ and vanishes, and that is the reading in which the two operations commute — which is to say that the order is a statement about which SMEFT one means.

So the chain is $\mathcal L_{\mathrm{SMEFT}}\to\mathcal L^{(4)}\to\mathcal L_{\mathrm{free}}\supsetneq\mathcal L_{\text{Force-Free}}$, with one operation per arrow and each operation labelled by what it does to the parameter set: remove the tower, change nineteen to ten, reduce the multiplicity. The category's seven Generalities articles are the properties a quadratic Lagrangian has when no vertex survives, and the free layer's twenty missing rows, fifty-three missing vertices and nine missing parameters are all counted at dimension four, where the missing tower was never counted in the first place.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| SMEFT | the Standard Model Effective Field Theory: every operator the broken-phase fields admit |
| $\mathcal L^{(4)}$ | the dimension-four term: the census, the display, forty-nine rows |
| the tower | the $d\ge5$ operators, with coefficients $C_i$ and one scale $\Lambda$ |
| $\mathcal L_{\mathrm{SMEFT}}$ | $\mathcal L^{(4)}$ plus the tower |
| the leading arrow | $p/\Lambda\to0$: removes $\Lambda$ and the $C_i$, error $(p/\Lambda)^2$ |
| de-gauging | the ray $g,g_{\mathrm Y},y_f,\varpi_{\mathrm{cpl}}\to0$ at $v\to\infty$, masses held |
| coupling-blind | a property of an operator whose coefficient is not a function of the display's couplings |
| generated tower | the tower produced by integrating out the display's own fields; its coefficients carry $g^2$ |
| general tower | the tower with free $C_i$; not a function of the display's parameters |

## Further Reading

- [De-Gauging: Nineteen Parameters to Ten](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html). The middle arrow, its ray, and the row-by-row arithmetic.
- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html). $\mathcal L^{(4)}$ written once, with every row numbered.
- [The Census Rule](the-census-rule-dimension-four-residual-invariance-and-one-canonical-term-per-field.html). The fourth condition, which is the truncation.
- [Local and Low Energy: The Derivative Cut](../articles_internal/archives/Approximations/local-and-low-energy-the-derivative-cut.html). The leading arrow, and the statement that the category is written at its leading order.
- [The Coefficients the List Carries](the-coefficients-the-list-carries-eighteen-constants-and-the-one-that-multiplies-no-piece.html). The trichotomy $10+1+8$ that the seventeen-to-ten count uses.
- [The Approximation Lattice](../articles_internal/archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html). The six coordinates, two of whose non-commutations this article's ordering constraint is not one of.
- [The Symmetry Group $\mathrm{SU}(1)$ of the Force-Free Case](the-symmetry-group-su1-of-the-force-free-case.html). The group at zero generators, which is the absence of a vertex read as a group.
