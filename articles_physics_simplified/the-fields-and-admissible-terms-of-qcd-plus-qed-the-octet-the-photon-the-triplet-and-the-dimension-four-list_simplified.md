# __The Fields and Admissible Terms of QCD+QED: The Octet, the Photon, the Triplet and the Dimension-Four List (simplified)__

----> <a href="../articles_physics/the-fields-and-admissible-terms-of-qcd-plus-qed-the-octet-the-photon-the-triplet-and-the-dimension-four-list.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** QCD+QED has three carriers — a massless gluon octet, a massless photon, and charged Dirac fermions — and its dimension-four admissible terms are exactly two curvature squares, the covariant Dirac kinetic terms, nine Dirac masses and the theta term.

## The Load-Bearing Ideas

### 1. The field content
| Field | Spin | Representation | Count | Mass |
|---|---:|---|---:|---:|
| gluon octet $G_{a,\imath}$ | 1 | $(\mathbf 8,0)$ | 8 colours $\times 2$ polarisations | 0 |
| photon $A_{\imath}$ | 1 | $(\mathbf 1,0)$ | 2 polarisations | 0 |
| quarks $q_f$ | $\tfrac12$ | $(\mathbf 3,Q_f)$ | 6 flavours $\times 3$ colours | $m_f$ |
| charged leptons $\ell_\alpha$ | $\tfrac12$ | $(\mathbf 1,-1)$ | 3 species | $m_\alpha$ |

There is no scalar. The quark charges are $+\tfrac23$ for $u,c,t$ and $-\tfrac13$ for $d,s,b$; the leptons have charge $-1$.

### 2. The census rule
A term is admissible iff it is a Lorentz scalar, gauge invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, built from these fields, and of dimension at most four.

### 3. The complete dimension-four list
| Piece | Expression | Dimension |
|---|---|---:|
| Gluon kinetic | $-\tfrac14 G_{a,\imath\jmath}G_{a,\imath\jmath}$ | 4 |
| Photon kinetic | $-\tfrac14 F_{\imath\jmath}F_{\imath\jmath}$ | 4 |
| Quark Dirac | $\sum_f\bar q_f(\mathbf D-m_f)q_f$ | 4 |
| Lepton Dirac | $\sum_\alpha\bar\ell_\alpha(\mathbf D-m_\alpha)\ell_\alpha$ | 4 |
| Theta | $\dfrac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}$ | 4 |

with
$$
D_{\imath}=\partial_{\imath}-i g_s T_{a} G_{a,\imath}-i e Q A_{\imath},
$$
$T_{a}=\lambda_{a}/2$ the eight Gell-Mann generators, and $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$.

### 4. Each absence is a statement
- **Gauge-boson masses** are forbidden: $G_{a,\imath} G_{a,\imath}$ and $A_{\imath} A_{\imath}$ are not gauge invariant.
- **Gluon self-couplings** are not separate rows; they sit inside the curvature square, because $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}$.
- **Photon self-coupling** is absent: $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$ has no commutator.
- **Kinetic mixing** $F_{\imath\jmath}G_{a,\imath\jmath}$ vanishes in colour (trace of one generator).
- **Four-fermion operators** have dimension six and belong to the tower.
- **Theta**: only $\theta_{\mathrm{QCD}}$; $F\tilde F$ brings no independent angle.

### 5. Numerical data behind the list
$\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, $C_A=3$, $C_F=\tfrac43$, $T_R=\tfrac12$. The electromagnetic charge sum is
$$
\sum_{\text{fermions}}N_cQ_f^2=3\left(3\cdot\frac49+3\cdot\frac19\right)+3\cdot 1=8.
$$
The field count is $8+1=9$ gauge fields, six quark flavours with three colours plus three charged leptons, and nine masses.


### 6. Additional review points
- The fields are one gluon octet, one photon, six coloured quark Dirac species, and three colour-singlet charged leptons.
- No scalar, weak boson, or neutrino field appears in the list.
- Dimension-four gauge invariance leaves only the two curvature squares, the Dirac kinetic terms, the nine mass terms, and the theta term.
- A mixed colour-electromagnetic field-strength term cannot be built because the photon is a colour singlet.
- Four-fermion operators are dimension six and therefore outside the renormalisable census.

### Why this article is longer than a bare definition

The full article runs the operator census step by step, explains the exclusion of mixed gauge terms and four-fermion terms, and records the discrete colour and charge assignments that fix the field table.


### 7. Key checks and limits

**Derivation snapshot.** The census lists all gauge-invariant local operators without derivatives beyond those required by Lorentz invariance. For the gauge fields the only dimension-four Lorentz scalars are $G_{a,\imath\jmath}G_{a,\imath\jmath}$ and $F_{\imath\jmath}F_{\imath\jmath}$; a mixed term $G_{a,\imath\jmath}F_{\imath\jmath}$ would be a colour octet and cannot be formed because the photon curvature is a colour singlet, so any contraction with $G_{a}$ leaves a free adjoint index.

**Counting check.** The field table has eight gluons plus one photon, six quark species with three colours each, and three charged leptons; the independent parameters are $g_s,e$, the nine masses and $\theta_{\mathrm{QCD}}$.

**Limit check.** Deleting the photon and the three leptons leaves the octet and six quarks with seven parameters plus theta; deleting the octet and theta leaves the photon and nine species with one coupling plus nine masses.


**Place in the category.** The field list is assembled into a density in The Density and Action of QCD+QED, given a group-theoretic basis in The Symmetry Group, and counted in The Content and Coefficients of QCD+QED. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The content of QCD+QED is a gluon octet, a photon, six coloured quark Dirac fields and three colour-singlet charged-lepton Dirac fields. A term is admitted only if it is a Lorentz scalar, gauge invariant, built from these fields, and of dimension at most four. The resulting list is the two curvature squares, the two covariant Dirac kinetic terms, nine Dirac masses and the theta term. Gauge invariance forbids boson masses and photon self-coupling, while four-fermion operators lie above dimension four. No scalar, weak boson, neutrino or CKM entry appears.

## The One-Sentence Version
The dimension-four content is two curvature squares, two covariant Dirac kinetic terms, nine masses and $\theta_{\mathrm{QCD}}$, built from a gluon octet, a photon and nine charged Dirac species, with no scalar.

## What This Simplification Omits
The row-by-row census table with its forbidden and tower candidates, the biquaternion writing of the Dirac kinetic terms, the representation-trace details, and the discussion of what a colour-triplet or colour-singlet scalar would add are reduced to summaries. The full article states those arguments and checks explicitly.
