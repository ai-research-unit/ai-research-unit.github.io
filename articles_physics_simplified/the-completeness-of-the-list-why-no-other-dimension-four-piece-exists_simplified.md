# __The Completeness of the List: Why No Other Dimension-Four Piece Exists (simplified)__

----> <a href="../articles_physics/the-completeness-of-the-list-why-no-other-dimension-four-piece-exists.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The forty-seven pieces of the census rule are all of them, and the proof is by a method that cannot miss a term: sort every candidate by how many fermions it carries and how many derivatives, list the members of each class by mass dimension, and answer for each whether it is in the list, forbidden, or admissible but redundant:

$$
\text{admissible}=\{\text{in the list}\}\cup\{\text{total derivatives}\}\cup\{\text{removable by a field redefinition}\}.
$$

This is not a proof from first principles of the Standard Model's content — the content is an input, fixed elsewhere; what is proved is that, given the content, the list is exhausted.

## The Load-Bearing Ideas

### 1. The method: two quantum numbers and one dimension

Every candidate is classified by the number of fermion fields $n_F\in\{0,2,4\}$, by the number of derivatives $n_D\in\{0,1,2\}$, and by its mass dimension; with $[V_{\imath}]=1$ for a vector field, $[h]=1$ for the surviving scalar, $[\tilde\Xi]=\tfrac32$ for a fermion field and $[\partial]=1$ for a derivative, the dimension is

$$
[\mathcal{O}]=n_V+n_h+\tfrac32n_F+n_D,
$$

and the condition is $[\mathcal{O}]\le4$. Lorentz invariance forces $n_F$ even and fixes how the spinor indices are contracted, gauge invariance fixes how the internal indices are contracted, and what remains is the arithmetic of the table. The classification cannot miss a term because a monomial is determined by its field content and its derivative count, and the table lists every field content with $n_F$ even and dimension at most four, so every monomial appears exactly once.

### 2. Two conditions, not one

The four conditions of the census rule — Lorentz scalar, residual invariance, dimension at most four, built from the mass eigenstates — admit candidates that are not in the Standard Model: $h\,F_{\imath\jmath}F_{\imath\jmath}$ and $h\,F_{\imath\jmath}\tilde F_{\imath\jmath}$ (summed with the metric signs) are residual invariants of low dimension, and something else must remove them. That something is descent: the broken-phase term must come from an invariant of the unbroken group or from its vacuum.

### 3. The bosonic classes

Without derivatives ($n_F=0$, $n_D=0$), by field content: the empty monomial has dimension $0$ and is the vacuum energy, not a particle term and fixed by renormalisation; $\sum_{\imath}\varepsilon_{\imath} V_{\imath} V_{\imath}$ has dimension $2$ and is admitted for $W$ and $Z$ only, being forbidden for the photon and the gluons by residual invariance — a mass term for an unbroken connection is not invariant, one argument with four instantiations; $h^2$ at dimension $2$ is the Higgs mass piece; $h^3$ at dimension $3$ is the cubic self-coupling; $h\,V_{\imath} V_{\imath}$ at dimension $3$ gives the two $hVV$ pieces with $M_\gamma=M_g=0$; $h^4$ at dimension $4$ is the quartic self-coupling; $h^2V_{\imath} V_{\imath}$ at dimension $4$ gives the two $hhVV$ pieces; and $V_{\imath} V_{\imath} V_{\jmath} V_{\jmath}$ at dimension $4$ is admitted for four charged vectors, which is two of the four quartic structures.

The $V^4$ row needs the convention stated: with self-interactions folded into the curvatures the four-vector structures are not separate rows but vertices, and the row is listed here because completeness is asked of monomials and the four monomials exist.

With two derivatives ($n_F=0$, $n_D=2$): $V_{\imath} V_{\jmath}$ at dimension $4$ is admitted four times, for the four field-strength pieces; the mixed $\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath} Z_{\imath\jmath}F_{\imath\jmath}$ at dimension $4$ is not in the list, being removable by the rotation to mass eigenstates; $h\,h$ at dimension $4$ is the Higgs kinetic piece; $h\,V_{\imath}$ at dimension $3$ is a total derivative or removable by a shift of $V$; $h\,h\,V_{\imath}$ at dimension $4$ is a total derivative; and $h\,V_{\imath} V_{\jmath}$ at dimension $5$ is excluded by dimension, being the loop-induced family.

The mixed curvature row is a redundancy and not an absence: before the rotation the neutral kinetic terms are the two separate $W_3$ and $B$ curvatures, and a mixed $W_{3,\imath\jmath}B_{\imath\jmath}$ term is forbidden by the product structure of the two factors, so the rotation that diagonalises is what removes it. And $h\partial hV$ is the sharpest redundancy: $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} h\,Z_{\imath}$ has dimension three and is a residual invariant, so the four conditions admit it; it is absent in unitary gauge because the Goldstone it would mix with is set to zero, and in a general gauge it is removed by the shift $Z_{\imath}\mapsto Z_{\imath}+\partial_{\imath} h$ at the cost of a shift in the $Z$ mass term.

### 4. The fermionic classes

With two fermions: $\bar{\tilde\Xi}\tilde\Xi$ at dimension $3$ gives nine of the twelve masses, with no ancestor for the neutrino; $\bar{\tilde\Xi}\tilde\Xi h$ at dimension $4$ gives the nine Higgs–fermion pieces; the pseudoscalar version is removable by a chiral rotation; $\sum_{\imath}\varepsilon_{\imath}\bar{\tilde\Xi}\mathbf{g}_{\imath}\tilde\Xi V_{\imath}$ at dimension $4$ gives five interaction rows — QCD, QED, the two charged currents, the neutral current — which with the twelve kinetic rows make the seventeen of $\mathcal L_{1/2}$; $\sum_{\imath}\varepsilon_{\imath}\bar{\tilde\Xi}\mathbf{g}_{\imath}\tilde\Xi\partial_{\imath}$ at dimension $4$ gives twelve kinetic pieces; and both $\bar{\tilde\Xi}S_{\imath\jmath}\tilde\Xi V_{\imath\jmath}$ and $\bar{\tilde\Xi}\tilde\Xi h^2$ at dimension $5$ are excluded by dimension, the former being the dipole family.

With four fermions every monomial has dimension six, since $4\times\tfrac32=6$, and is excluded by dimension alone — the class an effective field theory adds. An odd number of fermions is excluded by Lorentz invariance, since a Lorentz scalar needs an even number of spinors; the one exception in principle is a spin-$\tfrac32$ field, which the content does not carry.

### 5. Five exclusions, one at a time

| Candidate | Dimension | Why it is not in the list |
|---|---|---|
| $m_\gamma^2\sum_{\imath}\varepsilon_{\imath} A_{\imath} A_{\imath}$ | $2$ | forbidden: a mass for an unbroken connection |
| $m_g^2\sum_a\sum_{\imath}\varepsilon_{\imath} G_{a,\imath}G_{a,\imath}$ | $2$ | forbidden, the same argument, colour adjoint |
| $\tfrac12m_\nu\bar\nu_{L,c}\nu_L$ | $3$ | no dimension-four ancestor: the operator is dimension five before breaking |
| $h\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath} F_{\imath\jmath}F_{\imath\jmath}$ | $5$ | dimension, and no ancestor; generated at one loop |
| $\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}\bar{\tilde\Xi}S_{\imath\jmath}\tilde\Xi F_{\imath\jmath}$ | $5$ | dimension; the anomalous moment is a loop effect |

The neutrino mass deserves its own paragraph because the residual criterion admits it: $\tfrac12m_\nu\bar\nu_{L,c}\nu_L$ carries no colour, no charge and dimension three, so a list built on residual invariance alone would contain it — it is excluded because the broken-phase term has to come from somewhere, and its only ancestor is the Weinberg operator, dimension five before breaking, which requires a right-handed neutrino or an inverse scale. The CP-odd $hF\tilde F$ is the exclusion that tests descent: dimension three if written with a massless photon and a single $h$, CP-odd, invariant under colour and electromagnetism, removed by nothing in the residual criterion — what removes it is that the CP-odd dimension-four objects of the unbroken group are $\sum_aG_a\tilde G_a$, $W\tilde W$ and $B\tilde B$, and all three are total derivatives, so the family has no ancestor.

### 6. Three ways a term leaves the list without being forbidden

A candidate can be admissible and still not be a piece, by three mechanisms that must be kept apart from the exclusions: a *total derivative* changes no equation of motion and no vertex, as $\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath} F_{\imath\jmath}\tilde F_{\imath\jmath}$, $\sum_aG_a\tilde G_a$ and $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(h\partial_{\imath} h)$ all are; a *field redefinition* moves the term into others without changing any observable, as the $\gamma$–$Z$ rotation removes the mixed curvature; and the *equations of motion* make a term vanish on the free equations, so it can be removed order by order, as $h\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} Z_{\imath}$ after the shift.

The total-derivative class is where $\theta_{\mathrm{QCD}}$ lives: $\sum_a\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath} G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}$ is a total derivative, contributes no vertex at any order in the tree expansion, and its effect is entirely quantum. The distinction has a measurable consequence, and the three statements differ: a forbidden term is absent at every order; a redundant term is present in intermediate steps and cancels in the answer; a total derivative is present in the Lagrangian and absent from every amplitude — a reader who runs them together will think the $\theta$ term is forbidden, which it is not.

The check on the whole: the admitted rows give $2+1+1+2+2+4+4+1+1$ bosonic and $9+9+5+12$ fermionic pieces, which regroup into the ten groups of the summation; nine rows carry a member of the list; the four-fermion row holds since $4\times\tfrac32=6$; and the six ancestors of the full Lagrangian density are all dimension four, every admitted row being an image of one of them.

## Five-Sentence Summary

1. Every candidate is sorted by fermion number $n_F\in\{0,2,4\}$ and derivative count $n_D\in\{0,1,2\}$, with dimension $n_V+n_h+\tfrac32n_F+n_D\le4$, so no monomial can be missed.
2. The census rule's four conditions are not enough on their own — they admit $hF_{\imath\jmath}F_{\imath\jmath}$ and $hF\tilde F$ — so a second condition, descent from an invariant of the unbroken group or its vacuum, is required.
3. The bosonic rows then resolve cleanly, with the vector masses admitted only for $W$ and $Z$, the mixed curvature removable by the rotation to mass eigenstates, and $h\partial hV$ removable by a shift of $Z$.
4. The fermionic rows give nine masses with no neutrino ancestor, nine Higgs–fermion pieces, five currents and twelve kinetic pieces, while four-fermion monomials at dimension six and odd fermion numbers are excluded outright.
5. A term can fail to be a piece without being forbidden — by being a total derivative, by a field redefinition, or by the equations of motion — which is where $\theta_{\mathrm{QCD}}$ lives, present in the Lagrangian and absent from every amplitude.

## One-Sentence Version

Sorting every monomial by fermion number and derivative count and demanding dimension at most four shows that the only candidates outside the forty-seven pieces are total derivatives or removable by field redefinitions, provided descent from the unbroken group is imposed as well as residual invariance.

## What This Simplification Omits

- The summary, notation table, further reading, the eight numbered checks in their original numbering, and the companion citations to the obstruction, gauge self-interaction, loop-induced-pieces, theta-parameter and full-Lagrangian articles.

Kept: the claim and the boxed admissibility identity; the "not from first principles" limit; the full classification with the dimension formula and its four field dimensions; the argument that no monomial is missed; the two extra candidates $hFF$ and $hF\tilde F$ and the need for descent; every row of the bosonic tables without derivatives and with two derivatives, including the vacuum-energy row and the $M_\gamma=M_g=0$ reading; the $V^4$ convention note; the mixed-curvature redundancy with the pre-rotation kinetic terms; the $h\partial hV$ shift argument; every fermionic row with its count; the four-fermion and odd-fermion exclusions with $4\times\tfrac32=6$; the five-row exclusion table; the neutrino ancestor argument with the Weinberg operator; the $hF\tilde F$ descent argument with the three CP-odd total derivatives; the three mechanisms with their examples; the $\theta_{\mathrm{QCD}}$ placement; the three-way distinction with its measurable consequence; and the admitted-row arithmetic.
