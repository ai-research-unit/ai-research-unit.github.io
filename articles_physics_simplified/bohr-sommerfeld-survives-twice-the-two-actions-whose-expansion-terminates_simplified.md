# __Bohr–Sommerfeld Survives Twice: The Two Actions Whose Expansion Terminates__ (simplified)

----> <a href="../articles_physics/bohr-sommerfeld-survives-twice-the-two-actions-whose-expansion-terminates.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is a simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The corner's quantisation condition is exact for the Coulomb problem and the harmonic oscillator and for nothing else, because those are the two actions whose expansion stops. It is not approximately right in general and exactly right in two cases; it is exact wherever the neglected term is absent, so the boundary of its exactness is a statement about the potential.

$$
\boxed{\;
\oint p\,dq=n+\tfrac12,
\qquad
\text{exact for }V\propto r^{2}\ \text{and}\ V\propto-\frac1r
\;}
$$

## The Load-Bearing Ideas

### 1. The condition

For a bound orbit with two smooth turning points, $\oint p\,dq=n+\tfrac12$. It reproduces the
oscillator spectrum $\frac{\omega}{2\pi}(n+\tfrac12)$ and the hydrogen spectrum $-4.444\times10^{-28}/n^{2}$ exactly. A wrong
index would cost the zero-point energy: with $\gamma=0$ the oscillator ground state would be $0$ instead of
$\frac{\omega}{4\pi}$ .

### 2. The expansion is a series in the action quantum $1/(2\pi)$

Writing the wavefunction as $\exp(2\pi iS)$ and expanding $S=S_0+\frac{S_1}{2\pi}+\cdots$, the leading term gives the condition and the next terms are corrections. The first correction is proportional to the Schwarzian derivative $\{S_0,q\}$.

### 3. Two potentials have a vanishing Schwarzian

For the oscillator, $S_0'$ is the square root of a quadratic. For Coulomb, after the Langer replacement
$l(l+1)\to(l+\tfrac12)^{2}$, $S_0'$ is the square root of a quadratic in $1/r$. In both cases the
Schwarzian vanishes and every higher correction vanishes with it. The pair is the pair of Bertrand's
theorem: $1/r$ and $r^{2}$ are also the only central potentials whose bound orbits all close, and both facts
come from the momentum being the square root of a quadratic.

### 4. The expansion stops, it does not merely converge

When the Schwarzian is zero, all higher terms are powers of zero. The series terminates at the leading term,
which is why the condition is exact and not approximate in these two cases. The claim needs a qualifier: the
Morse and Pöschl–Teller potentials are WKB-exact too, so two is a statement about power-law potentials and
not about all potentials.

| potential | Schwarzian | condition exact? |
|---|---|---|
| oscillator | $0$ | yes |
| Coulomb (Langer) | $0$ | yes |
| constant field | $0$, one turning point | no, needs Airy |
| quartic | nonzero | no, asymptotic |

### 5. Exactness needs the Langer correction

The Coulomb case is exact only for the modified condition, with $l(l+1)$ replaced by $(l+\tfrac12)^{2}$. Without the replacement the centrifugal barrier defeats the WKB phase at the origin and the condition fails for $l=0$.

### 6. The boundary is drawable

The exactness class is the set of potentials whose action has a vanishing Schwarzian with two turning points. The quartic fails the first test; the constant field fails the second. The boundary is a property of the potential, not of the rule.

### 7. The Maslov half is not the Thomas half

The $\tfrac12$ in the condition is the Maslov offset at two turning points; the $\tfrac12$ in the Thomas half is a ratio of a commutator to an orbital term. The number recurs and the facts do not.

## What Is Not Claimed

- It does not claim the condition is exact for every solvable potential; the Morse potential is a counterexample.
- It does not claim the condition is always asymptotic; it is exact where the expansion stops.
- It does not claim the half-integer offset is universal; it depends on the turning-point count.
- It does not claim the Maslov half and the Thomas half are the same fact.

## Five-Sentence Summary

1. The Bohr–Sommerfeld condition is $\oint p\,dq=n+\tfrac12$.
2. It is exact for the oscillator and the Coulomb problem.
3. The reason is that the WKB expansion terminates for both, since the action's Schwarzian vanishes.
4. A quartic potential has a nonzero Schwarzian and only an asymptotic condition.
5. The Coulomb case needs the Langer replacement to be exact.

## One-Sentence Version

The condition survives twice because the expansion stops twice, and it stops exactly where the action's Schwarzian vanishes.

## What This Simplification Omits

- The WKB derivation, the Langer proof, the Maslov-index theory, and the further reading.

Kept: the condition; the series; the Schwarzian; the table; the Langer correction; the boundary; the Maslov-half distinction.
- The derivation of the Langer replacement from the origin behaviour.
- The proof that the Schwarzian vanishes for the Coulomb action.
- The Maslov index for four turning points.
- The WKB treatment of the Morse potential.
