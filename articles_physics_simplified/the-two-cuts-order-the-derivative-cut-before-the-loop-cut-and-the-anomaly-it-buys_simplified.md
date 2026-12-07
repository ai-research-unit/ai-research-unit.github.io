# __The Two Cuts' Order: $p/\Lambda$ Before $\frac{1}{2\pi}$ and the Anomaly It Buys__

----> <a href="../articles_physics/the-two-cuts-order-the-derivative-cut-before-the-loop-cut-and-the-anomaly-it-buys.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The derivative cut must come before the loop cut. In that order the coefficients are matched while the loop still exists — the Pauli coefficient $a_e=\alpha/2\pi=1.1614\times10^{-3}$ and the anomaly's $e^{2}/4\pi^{2}=\alpha/\pi$ — and the loop cut then deletes the loop without deleting the numbers. In the reverse order the anomaly and $a_e$ are zero, with nothing to return to; and where a regulator acts before the cut, it buys a spurious $F\tilde F$ term of order one times $\alpha/\pi$.

$$
\boxed{\;
\frac{p}{\Lambda}\to0\ \text{then}\ \varepsilon_{\mathrm{cls}}\to0:\ \ a_e=\frac{\alpha}{2\pi},\ \partial_\mu j^{\mu}_{5}=\frac{e^{2}}{4\pi^{2}}F\tilde F
\qquad\text{against}\qquad
\varepsilon_{\mathrm{cls}}\to0\ \text{then}\ \frac{p}{\Lambda}\to0:\ \ a_e=0,\ \text{no anomaly}
\;}
$$

## The Load-Bearing Ideas

### 1. The two cuts

The derivative cut truncates the momentum dependence at $p/\Lambda$ and preserves every symmetry, because each operator is built from the full theory's fields. The loop cut is $\varepsilon_{\mathrm{cls}}\to0$: it deletes the closed fermion line, and with it the triangle that supplies $a_e$ and the anomaly. It is an exact deletion, not a truncation — which is why the two orders give two different theories.

### 2. Why the order matters

If the derivative cut is first, the coefficients are matched while the loop is present, so $a_e=\alpha/2\pi$ and the anomaly are numbers carried by the local operators; the loop cut then removes the loop and leaves the numbers. If the loop cut is first, the matching has no loop to compare against and returns zero for both, and no later step recovers them, because the classical theory has no process that fixes them. The difference is the whole anomalous moment, $\alpha/\pi=2.32\times10^{-3}$.

### 3. What the order buys

| statement | right order | reverse order |
|---|---|---|
| $a_e$ | $\alpha/2\pi=1.1614\times10^{-3}$ | $0$ |
| anomaly's coefficient | $e^{2}/4\pi^{2}=\alpha/\pi$ | $0$, or $e^{2}/4\pi^{2}+c_{\mathrm{reg}}$ with a regulated loop |
| coefficients | matched | nothing to match |
| symmetry | protected | broken at the cutoff, if a loop is regulated first |

The spurious coefficient is not small: it is order one times $\alpha/\pi$, a first-order error and not a correction.

### 4. The regulators

Where a loop is computed before the cut, the regulator matters: dimensional regularisation preserves the gauge symmetry, so $c_{\mathrm{reg}}=0$, while a hard cutoff gives $c_{\mathrm{reg}}\neq0$ unless the cutoff is gauged. With the derivative cut first the regulator never acts on the modes where it would break the symmetry, and the choice is safe.

### 5. The matching's place

The matching at $\Lambda$ fixes the coefficients by comparing the two theories' $S$-matrices, and the regulator's term is in neither. Doing the matching after the derivative cut is the order's enforcement, and the check is the equality of the effective theory's anomaly to the full theory's.

### 6. The diagnosis

A calculation with a spurious $F\tilde F$ term is diagnosed by the coefficient's dependence on the cutoff's details. The symptom is the cutoff dependence, and the diagnosis is the order's test.

## The Order's Consequences

| order | vertex coefficient | anomaly | $c_F$ |
|---|---|---|---|
| derivative cut first | $\alpha/2\pi$ | $e^{2}/4\pi^{2}$ | $1+\alpha/2\pi$ |
| loop cut first | $0$ | $0$ | $1$ |

### 7. Where the numbers live

The anomalous coefficients live in the full amplitude, so they must be read in the matching—before the loop is removed. Once the loop is off, no later step can restore them, and the truncated theory is classical in every coefficient.

### 8. Why this is a claim and not a convention

Two orders give two different coefficient lists, and only one of them reproduces the measured $a_e$ and the measured anomaly. The order is therefore fixed by data, which is what makes the statement a claim about the density rather than a bookkeeping preference.

### 9. The regulator's placement

Inserting a regulator between the cuts restores the anomaly and adds the regulator's own coefficient; the order's protection is a statement about where the regulator sits, not about whether one exists. A Pauli–Villars regulator placed after the derivative cut cannot undo the loop's deletion.

## What the Article Does Not Claim

- It does not claim the anomaly's true value depends on the order.
- It does not claim the hard cutoff is unusable; it is unusable without gauging.
- It does not derive the anomaly.
- It does not claim the matching is optional.

## Five-Sentence Summary

1. The derivative cut $p/\Lambda\to0$ and the loop cut $\varepsilon_{\mathrm{cls}}\to0$ do not commute, and the derivative cut must come first.
2. In that order the coefficients are matched while the loop exists, so $a_e=\alpha/2\pi$ and the anomaly $e^{2}/4\pi^{2}$ survive as numbers.
3. In the reverse order both are zero, and nothing later recovers them.
4. A regulated loop taken before the cut can also buy a spurious $F\tilde F$ term of order one times $\alpha/\pi$.
5. The check is that the effective theory's coefficients equal the full theory's.

## One-Sentence Version

Taking the derivative cut before the loop cut matches $a_e=\alpha/2\pi$ and the anomaly while the loop exists, so both survive the deletion of the loop, while the reverse order returns zero and, with a symmetry-breaking regulator, adds a spurious $F\tilde F$ term of order one times $\alpha/\pi$.

## What This Simplification Omits

- The conventions preamble, the regulator discussion's detail, the effective theory's construction, the applications, the fifteen-item checks list, the notation table and the further reading.

Kept: the two cuts; why the order matters; the two-order comparison; the regulators' behaviour; the matching's enforcement; the diagnosis.
