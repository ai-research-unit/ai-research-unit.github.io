# __The Generating Functional of the Primordial Model: Sources for the Quartet, the Eight and the Fifteen (simplified)__

----> <a href="../articles_physics/the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The primordial generating functional is the general object written on this model's carriers, and the source roster is forced rather than chosen: sixteen real sources on the Hermitian scalar, sixteen odd ones on the eight Weyl fields, fifteen on the connections and thirty on the ghosts — one per carrier, with the index structure and the statistics of the field it probes, because a source is defined by the pairing and the pairing is the model's real form.

Nothing in the integral is new. What the model supplies is the roster, the affine measure on the connections, and the three entries the density writes and the ledger does not count.

## The Load-Bearing Ideas

### 1. What a source can and cannot see

Three responses and no more: the one-point function, the connected two-point function, and the Legendre relation $\delta\Gamma/\delta\langle\phi\rangle=-\tilde J$. In the free case the scalar's kernel is $\operatorname{diag}(\mu_{\Xi},\ \mu_{\Xi}+4\mu_{s})$ on the traceless fifteen and on the trace, so a source along the identity and a source in a traceless direction get different answers, and sixteen directions do not give sixteen answers.

The three responses are worth naming once, because the roster's whole point is which of them a given source reaches. Differentiating once gives the one-point function — a response that is nonzero only for $J_{H}$-like sources on a field with an expectation. Differentiating twice and taking the logarithm gives the connected two-point function, which is the propagator and hence the mass. And the Legendre transform is the statement that the source is minus the derivative of $\Gamma$ at the classical field, $\delta\Gamma/\delta\langle\phi\rangle=-\tilde J$, which is the only one of the three that is a relation between two functionals rather than a number.

Three things no source reaches: the **angle** (it multiplies a winding, not a carrier), the **gauge orbit** (a source couples to a representative, and the fixing is what removes the orbit), and the **overall normalisation** (it cancels in every normalised correlator).

### 2. A source is the conjugate of what its row carries

The pairing for the even carriers is $\langle\tilde Q,\tilde Q_{1}\rangle=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde Q_{1})$; for the odd ones it is the Berezin pairing, and the product of two odd objects is even. So an even field takes an even source and an odd field an odd one, or the series in the source stops at degree one for the wrong reason.

The connection's source is fifteen because the connection is an element of the Lie algebra: $\operatorname{tr}(J_{A}A)$ pairs two algebra elements, and a source outside the algebra would not be gauge covariant. Every source has dimension $M^{3}$ — a density's dimension minus the field's — so the four rows of the roster are one object seen on four carriers.

The slots are worth adding up, because the sum is a check a reader can make without the table: even sources carry $16+15=31$ real slots and odd ones $16+30=46$, so the roster has $77$ source slots, four carriers one for one. And the dimensions agree — every source is $M^{3}$, a density's dimension minus the field's — which is the statement that a source is not a fourth kind of object but the same object read on a different carrier.

### 3. The measure is flat on the connections, and that is a theorem

The connections on a fixed bundle form an affine space: the difference of two is an algebra-valued one-form, and one-forms form a vector space. A translation-invariant measure therefore exists without any metric. The gauge volume is not divided out of it; the Faddeev–Popov identity inserts unity, and the determinant it inserts is written as an integral over Grassmann fields — which is why the ghosts are in the roster at all. Their one-point function vanishes, because ghost number is a symmetry, so a ghost source generates correlators and never shifts the vacuum.

The scalar's measure is flat too, but its flatness is a thinner statement than the connection's: the sixteen components are a basis of the Hermitian matrices, and only an orthogonal change of basis has unit Jacobian. That is the same ceiling the trace carries, and it is why the scalar measure is stated once in the machinery and never re-derived here.

### 4. Three entries the density writes and does not count

| entry | what it does to $Z$ |
|---|---|
| the fixing, one parameter $\zeta$ | a Gaussian in the gauge condition; its dependence cancels on shell against the longitudinal vector and the ghosts |
| fifteen ghosts in the adjoint | the Faddeev–Popov determinant; field-independent at the identity background |
| $\theta_{4}$ | a phase $e^{i\theta_{4}n}$ per winding sector, no row, removable by a chiral rotation of the sixteen |

The ledger counts eleven rows; the exponent counts thirteen. The difference is two pieces of machinery and one angle, and they are not the same kind of object: the first two make the integral well defined, the third is a parameter whose whole effect is a phase.

The arithmetic is $13=11+2$: eleven ledger rows, the fixing and the ghosts. The angle is not in that sum at all — it is not a row, and it does not multiply a field; it enters as $e^{i\theta_{4}n}$ on each winding sector. And the fixing's $\zeta$ is present in $Z$ explicitly, because it is not a symmetry of the integrand: it cancels later, between the longitudinal vector and the ghosts, and only for a physical quantity.

### 5. Two determinants drop out and two do not

At one loop $Z$ is the exponential of four determinants. The connection's and the ghost's are field-independent at $\Xi_{0}\propto\mathbb 1$, because $[\mathbb 1,t_{a}]=0$ and no vector mass depends on $\rho$; both drop from every ratio. The fermion's and the scalar's do not, and their signs differ:

$$
\mathcal{C}_{\mathrm{tot}}=\frac{1}{16\pi^{2}}\Bigl(9\lambda_{1}^{2}-\frac{y^{4}}{4}\Bigr),
\qquad
\mathcal{C}_{\mathrm{tot}}>0\iff y^{4}<36\lambda_{1}^{2}.
$$

So the scalar-only $0.0570\lambda_{1}^{2}$ is a ceiling and not the model's one-loop content.

The two silent determinants are silent for one reason: $M^{2}_{ab}\propto\operatorname{tr}([\Xi_{0},t_{a}][\Xi_{0},t_{b}])$ vanishes at $\Xi_{0}\propto\mathbb 1$, so no vector mass depends on $\rho$ and neither determinant does. That is also the limit of the result: at any background not proportional to the identity the gauge sector speaks, and the one-loop potential of this phase is a calculation at one background and not a general one.

### 6. The expansion point and its boundary

$\Xi=0$ is the minimum, the sixteen scalars are massive there at $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$, and the expansion is about a symmetric point — the masses are quadratic coefficients and not expectation values. The gauge sector is silent only at the identity direction, so the one-loop result is a restriction of the model and not a feature of it. And below $M_{\mathrm{VR}}$ the same integral is the restructuring's object: different group, different expansion point, different fields, and therefore a different article's subject.

Three consequences of expanding at a symmetric point are easy to state and easy to get wrong. A source on the scalar does not shift the vacuum, it probes it — the expectation is the $J\to0$ limit of a response. The gauge sector is silent only here. And the fermions are massive at the symmetric point only in the sense that $y\rho$ is nonzero once $\rho$ is, so the same Yukawa that gives no mass at $\Xi=0$ gives the whole of it at $\Xi\neq0$.

## What to Remember

The integral is general, the roster is forced, the measure is flat because connections are affine, the gauge volume is removed by an insertion, the ghosts are in the roster for that reason, and the two determinants that matter have opposite signs.
