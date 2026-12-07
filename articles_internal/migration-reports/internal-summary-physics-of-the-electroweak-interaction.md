# internal-summary-physics-of-the-electroweak-interaction

Internal file, class A, three units: two gauge-boson masses sharing one unit word, one Higgs mass, and a **lifetime in
microseconds** the sweep did not see.

## Values

| printed | replaced by |
|---|---|
| `$80.24$ and $91.51$ GeV` | `$2.6220\times10^{-18}$ and $2.9901\times10^{-18}$` |
| `found at $125$ GeV` | `found at $4.0845\times10^{-18}$` |
| `2.1873\ \mu\mathrm{s}` | `4.0572\times10^{37}` |

The lifetime is the session's one **time**: $2.1873\times10^{-6}\,\mathrm{s}\times1.854\,856\times10^{43}=4.0572\times10^{37}$, with
$1\ \mathrm{s}=1.854\,856\times10^{43}$ Planck times. The page's own check is the muon's $2.2\times10^{-6}$ s, and the
converted number keeps the same two figures.

## The sweep did not see the microseconds; the gate did

`2.1873\ \mu\mathrm{s}` is a unit written as a *product* of two `\mathrm` groups, `\mu` and `s`, and the sweep's
token pattern matches a single group. The gate's rule [1] caught it. **So the two instruments fail in opposite
directions**, and this file is the clean demonstration: sweep `RESULT PASS`, gate `FAIL (5 hard hits)`, and one of the
five a real unit. A migration that trusted only the sweep would have shipped a microsecond.

## The gate's other four hits were $\pi$ times $i$

`\pi i m`, `\pi n\vec U`, `(2\pi i\varkappa/h)` — all legitimate: $i$ is the imaginary unit and $m,n$ are the integers
the display itself declares with `m\equiv n\pmod 2`. Rewriting them with an explicit thin space,
`\pi\,i\,m` and `\pi\,n`, makes the multiplication visible and takes the gate's prompt as the invitation it is; nothing
in the mathematics changed. **No gate rule was widened**: a `\pi` followed by a letter is still a hit, because
`2\pi r` is exactly the missing-$\hbar$ shape the rule exists for.

## Left alone

$G_{\mathrm F}$, $m_\mu$, $m$, $e_t$, $\vec U$, $\varkappa_L$, $\varkappa_R$, $\mathrm{U}(2)$, the mod-2 condition,
$\alpha^{-1}$, $\rho$, $S$, $T$, $U$, and every ratio the summary quotes.

## Sentence

One, above §*the non-trivial claim* at the first Planck number of that section. `once`; sweep nine zeros; gate `PASS`.
