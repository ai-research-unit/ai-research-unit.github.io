# __The Wightman Axioms: Fields as Distributions, the Spectrum Condition and the Reconstruction (simplified)__

----> <a href="../articles_physics/the-wightman-axioms-fields-as-distributions-the-spectrum-condition-and-the-reconstruction.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The corpus states its axioms on the Euclidean side only. The Lorentzian axioms — the Wightman axioms — are five conditions on the unordered vacuum expectations, and only the last has content: positivity is what makes a Hilbert space, and the reconstruction is the quotient by the null space that positivity permits. On the Euclidean side the same five become the Osterwalder–Schrader five, with the pair (spectrum, positivity) collapsing into one inequality — reflection positivity.

## The Load-Bearing Ideas

### 1. The five axioms

$W_n(x_1,\dots,x_n)=\langle 0|\tilde{Ξ}_{\mathrm{fop}}(x_1)\cdots\tilde{Ξ}_{\mathrm{fop}}(x_n)|0\rangle$, **unordered** (the time-ordered one is $G_n$, and substituting it makes the locality axiom fail).

| axiom | statement | what it buys |
|---|---|---|
| **W0** temperedness | $W_n$ is a tempered distribution; fields are smeared, never valued at a point | a domain |
| **W1** covariance | unitary $U$ of the **covering** of the rotor group, vacuum invariant | kinematics |
| **W2** spectrum | $\mathrm{supp}\,\widehat{W_n}\subseteq\bar V_{+}$: future-directed, non-spacelike momenta; energy bounded below | particles |
| **W3** locality | $W_n$ symmetric in spacelike-separated arguments, minus for odd fields | microcausality |
| **W4** positivity | $\sum_{i,j}\langle f_i,W_{n_i+n_j}f_j\rangle\ge0$ | a Hilbert space |

Two chart-specific remarks: the **double cover** is where the spin–statistics minus sign lives (an odd field returns with $-1$ under $2\pi$), and W3 is exactly the propagator articles' statement that the Pauli–Jordan function vanishes outside the light cone.

### 2. Positivity is the whole content

W0–W3 are smoothness, symmetry and support. W4 is the only inequality, and it is what makes the reconstruction work:

1. **the pre-Hilbert space**: symbols $\Phi(f_1,\dots,f_n)|0\rangle$ with the form defined by $W_{m+n}$;
2. **W4**: the form is positive semidefinite;
3. **the quotient by the null space and completion**: the Hilbert space.

> Without positivity the null space is not a subspace, the quotient does not exist, and the construction stops at step two.

Three things fail W4 and pass the rest: a wrong-sign commutator, a formal perturbation series, and a gauge theory without ghosts. **The corpus's ghost sector is the third fix under another name.**

### 3. The correspondence with Osterwalder–Schrader

$$
S_n(\tilde R_{H,1},\dots)=W_n\big((ir'_{t,1},\vec r_1),\dots\big).
$$

| Lorentzian | Euclidean |
|---|---|
| W0 temperedness | E0 regularity |
| W1 covariance | E2 invariance |
| analyticity of the tube (*consequence*) | E1 analyticity (*axiom*) |
| **W2 + W4** | **E3 reflection positivity** |
| clustering | E4 clustering |

**The fourth row is the theorem's surprise**: one Euclidean inequality carries both a form and a spectrum, because a positive transfer matrix *is* a Hamiltonian bounded below. Analyticity moves the other way: a consequence of W2+W4 on the Lorentzian side, an axiom on the Euclidean side because there is no spectrum condition there to derive it from.

### 4. One operation, two faces — the corpus's paragraph

$$
\flat\tilde Q=\tilde Q\ \text{on }\mathbb{B}_{\Phi},
\qquad
\flat\tilde Q=-\tilde Q\ \text{on }\mathbb{B}_{\Psi}.
$$

In the **Euclidean** chart $\flat$ is the reflection's value-map, and its sign on $\mathbb{B}_{\Psi}$ is the sign the reflected field acquires. In the **Lorentzian** chart the same $\flat$ is the conjugation whose fixed and anti-fixed loci *are* the two sectors, and the sector on which it carries a sign is the one on which the biquaternion norm is indefinite.

> Reflection positivity and the Lorentzian positivity axiom are two readings of one operation, because $\flat$ is one map appearing in both — and the sign is the same sign in both readings.

What it is worth: a treatment without the algebra would have two unrelated statements (a reflection's sign, a form's definiteness) and no reason to expect them to coincide. What it is not: a proof of either axiom set — whether $\flat$'s form is *positive* is still an inequality.

### 5. Where the corpus's positivity actually lives

W4 needs a form whose null space is a subspace, so it is satisfied by the **real form** $\langle\tilde Q,\tilde Q_1\rangle=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^*\tilde Q_1)$, not by the **biquaternion norm** $\langle\cdot\rangle_\natural$, which is indefinite on $\mathbb{B}_{\Psi}$. The norm's indefiniteness is therefore not a failure of W4; it is a statement about a different object. **Keep the three forms apart**: plain bracket = scalar pairing, subscripted real form = the axiom's, norm = the one with the sign. A display that writes $\langle\tilde\Xi,\tilde\Xi\rangle<0$ and calls it a violation has used the norm where the axiom used the form.

## What the Axioms Do Not Do

- **No four-dimensional interacting example** — no axiom set has one, on either side.
- **No certification of perturbation theory**: the perturbative $W_n$ satisfy W0–W3 and fail W4; the chain converges (if at all) to something the axioms describe, and the axioms say nothing about the series.
- **No dynamics**: the $W_n$ are the theory; the equation of motion is the Schwinger–Dyson property they have.
- **No unique vacuum**: clustering is separate, and its failure is what the phase articles study.

## Five-Sentence Summary

1. Five conditions on the unordered vacuum expectations: temperedness, covariance, spectrum, locality, positivity — and only positivity has content.
2. Positivity is what lets the reconstruction quotient by a null space, and the quotient is the Hilbert space.
3. On the Euclidean side analyticity becomes an axiom and the pair (spectrum, positivity) becomes one inequality, reflection positivity, which is why a lattice can check it.
4. The map behind both positivity statements is the real structure $\flat$, whose sector sign is simultaneously the reflected field's sign and the norm's indefiniteness.
5. The corpus's W4 holds for the real form and not for the norm, which is the sentence that keeps its theory from appearing to fail its own axiom.

## One-Sentence Version

Five Lorentzian conditions, four of them smoothness and one of them positivity, reconstruct a theory from its vacuum expectations; the same five rotate into the Euclidean ones with the pair (spectrum, positivity) collapsing into reflection positivity, and the map behind both is the real structure $\flat$.

## What This Simplification Omits

- The reconstruction's step-by-step uniqueness argument.
- The full statement of the Osterwalder–Schrader theorem and its proof's structure (the companion owns it).
- The analyticity of the tube, derived rather than asserted.
- The relation to the continuum-Yang–Mills assessment's use of the reconstruction.
- The summary-of-notation table and the further reading.
