# __The Extension of the Central Phase: The Centre Bounds the Symmetry Group (simplified)__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics/the-extension-of-the-central-phase-the-centre-bounds-the-symmetry-group.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The framework's continuous symmetry is the central phase $\exp(i\theta_{\mathrm{cen}})e_t\cong\mathrm{U}(1)$ — central, compact and global — and it cannot be made local, because a connection is valued in the Lie algebra of its group, that algebra here is the one-dimensional span of $ie_t$, which is central, and a central generator produces a field that commutes with everything and therefore couples to nothing.

The article owns the statement of the *extension problem*, the reason the centre caps it, and the two candidate interpretations; it owns no new theorem.

## The Load-Bearing Ideas

### 1. Three properties of the central phase are its whole relevance

It is central: $\exp(i\theta_{\mathrm{cen}})e_t$ commutes with every element, so it acts by the same scalar at every element and in every subspace. It is compact: the parameter is an angle and the group is a circle, so its irreducible labels are integers and the internal charge it carries is discrete. And it is the whole continuous symmetry of the algebra that acts uniformly, because the centre is one-dimensional and every uniform continuous symmetry must be central — the corpus records this as "centrality is globality".

### 2. Why the minimal coupling cannot be localised

The minimal coupling asks for a phase $\theta_{\mathrm{cen}}(x)$ depending on the point and a connection $\tilde{A}_{\Phi,\imath}$ making $\partial/\partial x_{\imath}-iq\tilde{A}_{\Phi,\imath}$ phase-covariant. The framework has the phase and not the connection, and the reason is structural rather than technical: the "connection" a central generator produces cannot couple to anything, so the covariant derivative collapses to the ordinary one. A local central phase is therefore no connection theory at all: an abelian connection needs a matter field transforming non-trivially, and the framework's matter lives in modules on which a central phase acts by a scalar.

### 3. The group is $\mathrm{U}(2)$, and its structure is the structure of the centre

The intrinsic symmetry group is the $*$-unitary slice $U=\{\tilde Q:\tilde Q\tilde Q^{*}=e_t\}\cong\mathrm{U}(2)$, the central product $(\mathrm{SU}(2)\times\mathrm{U}(1))/\mathbb{Z}_2$, whose abelian factor is exactly the central phase:

| piece of the group | where it lives | what it does |
|---|---|---|
| $\mathrm{U}(1)$ | the centre, $\{\exp(i\theta_{\mathrm{cen}})e_t\}$ | the global phase, the discrete charge label |
| $\mathrm{SU}(2)$ | the unit quaternions, the real slice | the internal rotations acting on the module |
| $\mathbb{Z}_2$ | $\{\pm e_t\}$ | the identification, the spin double cover |

Why the extension cannot be a product, in one rotor sentence: a rotor is not central, since $\tilde uX\neq X\tilde u$ for a general element $X$ — indeed $\tilde ui\tilde u^{*}=i\,\mathrm{Sd}_{\tilde u}(\vec e_z)$, and the Hermitian pair turns the central $i$ only when the rotor is real — so an extension whose new factor commuted with everything would have to be the centre, which is one-dimensional and already used.

A larger group would need generators outside the centre and outside the real-quaternion triple, and there are none: the anti-Hermitian sector of $\mathbb{B}$ has real dimension four, giving $\mathfrak{u}(2)$ exactly, and the Cartan decomposition of that Lie algebra has the compact part $\mathfrak{u}(2)$ and no more — so the ceiling is a computation of the algebra, not a limit of ambition. The route past it is an enlarged carrier, $M_n(\mathbb{B})\cong M_{2n}(\mathbb{C})$, whose intrinsic symmetry group is $\mathrm{U}(2n)$ and which contains $\mathrm{SU}(3)$ for $n\ge2$. What the enlargement changes is the *algebra* and not its centre: every matrix algebra over $\mathbb{C}$ has centre the scalars, so the additional generators are non-central, and it is their presence, not a larger centre, that carries the larger group. The centre's role is exact and narrower than it looks: it is the whole of the algebra's *uniform* symmetry, so it fixes the abelian factor of the intrinsic group at $\mathrm{U}(1)$ and forbids a second uniform phase, and it does not by itself bound the group, which is bounded by the dimension of the anti-Hermitian sector.

### 4. The parity matching: the two factors are not independent

The central phase has period $2\pi i$, but its shifts are not independent of the module rotations. The kernel of the exponential on the diagonal part is the parity-matched lattice

$$
L=\pi im\,e_t+\pi n\vec U,\qquad m\equiv n\pmod2,
$$

so a shift by $2\pi i$ in the phase and a shift by $2\pi$ in the rotation are each allowed alone, while a half-shift $\pi i$ must be accompanied by a half-turn $\pi\vec U$. The kernel is therefore not the rectangular lattice $2\pi i\mathbb{Z}e_t\oplus2\pi\mathbb{Z}\vec U$, and the two factors of $\mathrm{U}(1)\times\mathrm{SU}(2)$ are not independent at the level of the exponent — the algebraic reason the central phase cannot be made local by itself.

### 5. The two readings, and the one clause that is false

Reading A — the central extension is the whole extension: the framework's symmetry group is the extension of $\mathrm{SU}(2)$ by the central phase, hypercharge is the central phase and weak isospin the module action, and the ceiling is a result about the algebra's symmetry group rather than a defect. The article labels this as an interpretation: the algebra fixes the group and not the names of its factors.

Reading B — the central phase is the trace of a local structure: the framework should carry a local structure, and the central phase is the shadow of a connection the algebra does not contain, so the interesting object is the obstruction itself — a local phase theory needs a non-central generator, the algebra has none, and the minimal carrier on which the obstruction lifts is the enlarged one. This reading makes the ceiling a constructive programme — which carrier, which module, which connection — and it is the one under which the grand-unification articles work.

The two are not contradictory: the first states what the framework *has*, the second what it would *need*, and the disagreement is about which question is being asked.

What Reading A cannot deliver: its hypercharge clause is false, and the disproof is one paragraph. Writing $\mathfrak{u}(2)=\mathfrak{su}(2)\oplus\mathfrak{u}(1)$ by the trace decomposition, any Lie-algebra isomorphism onto that direct sum carries the centre onto the centre, because the centre is an invariant of the algebra and not of a chosen splitting; the centre of $\mathfrak{u}(2)$ is the line $\mathbb{R}\,ie_t$, and the line is one-dimensional — so a connection valued in $\mathfrak{u}(1)$ couples to every field through the same scalar and cannot distinguish the two values, which is what hypercharge must do. So both readings survive with that clause removed: Reading A remains true as a statement about the group — the symmetry group is $\mathrm{U}(2)$, the abelian factor is the central phase, and the ceiling is exact — and what it cannot also claim is that this phase *is* hypercharge; Reading B is untouched, since it already denies that the algebra contains the needed structure.

### 6. What is not claimed

The article does not claim that the central phase is able to be made local in the sense of producing a propagating abelian connection: it claims that the framework's continuous symmetry is the central phase and that the algebra supplies no non-central generator with which to localise it. It does not claim that the ceiling is permanent — the ceiling is a statement about $\mathbb{B}$, and the enlarged carriers pass it, at a price stated elsewhere. It does not claim that the framework's $\mathrm{U}(1)$ is the electromagnetic one: identifying the central phase with hypercharge, with electric charge, or with a global phase of the state module is an interpretation of the framework and not a consequence of the algebra, and no experiment is proposed.

### 7. The physical readings

The centre is the symmetry group's abelian factor: the algebra's one continuous uniform symmetry is the abelian factor of its intrinsic symmetry group, so a framework whose only uniform symmetry is a phase is a framework with a $\mathrm{U}(1)$ factor and no more. Compactness is the discreteness of the charge: the charge is discrete because the phase is a circle, the same mechanism as the compact group of the localisation ceiling. Non-centrality is non-locality's algebraic price: a local symmetry costs a non-central generator, so the framework's globality is what it pays for having a scalar centre, and the enlargement is what it would pay to escape.

## Five-Sentence Summary

1. The central phase $\exp(i\theta_{\mathrm{cen}})e_t\cong\mathrm{U}(1)$ is central, compact and the algebra's whole uniform continuous symmetry, carrying a discrete charge.
2. Its localisation fails structurally: a connection is valued in the Lie algebra, that algebra is the central line $\mathbb{R}\,ie_t$, and a central connection commutes with everything and couples to nothing.
3. The intrinsic group is $\mathrm{U}(2)=(\mathrm{SU}(2)\times\mathrm{U}(1))/\mathbb{Z}_2$ with the central phase as its abelian factor, and the size four of the anti-Hermitian sector caps it; a bigger group needs an enlarged carrier $M_n(\mathbb{B})\cong M_{2n}(\mathbb{C})$ with $\mathrm{U}(2n)$ and non-central generators, not a bigger centre.
4. The kernel $L=\pi im\,e_t+\pi n\vec U$ with $m\equiv n\pmod2$ is not rectangular, so the phase and the rotation are not independent at the level of the exponent.
5. Two readings are stated and neither chosen — the central extension as the whole extension, and the central phase as the trace of a local structure — with Reading A's hypercharge clause refuted because a one-dimensional central line cannot distinguish the two values.

## One-Sentence Version

The centre gives the framework an exact, compact, global $\mathrm{U}(1)$ and thereby caps its symmetry group at $\mathrm{U}(2)$, since a local abelian connection needs a non-central generator the algebra does not have — and that same centrality is why the phase cannot be hypercharge.

## What This Simplification Omits

- The summary, notation table, further reading, the ownership list of parent articles, and the corpus-internal cross-reference to where the hypercharge refusal is computed with its assignment table.

Kept: the claim; the article's ownership statement; the three properties with centrality, compactness and discreteness of charge; the minimal-coupling demand with $\partial/\partial x_{\imath}-iq\tilde{A}_{\Phi,\imath}$ and the collapse of the covariant derivative; the $*$-unitary slice with the quotient; the three-row group table; the rotor non-centrality with $\tilde ui\tilde u^{*}=i\mathrm{Sd}_{\tilde u}(\vec e_z)$; the dimension-four ceiling and the $\mathfrak{u}(2)$ Cartan statement; the $M_n(\mathbb{B})\cong M_{2n}(\mathbb{C})$ enlargement with $\mathrm{U}(2n)$ and $\mathrm{SU}(3)$ for $n\ge2$; the centre-as-uniform-symmetry qualification; the parity-matched lattice display and the non-rectangular comparison; both readings in full; the centre-invariance disproof of the hypercharge clause; the three "what is not claimed" items; and the three physical readings.
