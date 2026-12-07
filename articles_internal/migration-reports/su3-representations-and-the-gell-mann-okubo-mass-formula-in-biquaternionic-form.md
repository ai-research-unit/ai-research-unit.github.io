# su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form

Class A, 10 units, and the first page whose numbers were MeV with the unit only in the neighbouring cell — the table
header said "$\mathrm{kg}$" over four bare integers. Seven conversions, one instrument false positive.

## Values

| where | printed | replaced by | arithmetic |
|---|---|---|---|
| table, $Ζ$ row | $1318$ (MeV) | $4.307\times10^{-20}$ | $1318\times10^{6}\times3.267\,634\times10^{-29}$ |
| table, $\Sigma$ row | $1192$ | $3.895\times10^{-20}$ | |
| table, $\Lambda$ row | $1115$ | $3.643\times10^{-20}$ | |
| table, $N$ row | $939$ | $3.068\times10^{-20}$ | |
| §*Check* | $m_N=938.918$, $m_\Lambda=1115.683$, $m_\Sigma=1193.154$ | $3.0680$, $3.6456$, $3.8988\times10^{-20}$ | |
| §*Check* | $m_Ζ=2.3495\times10^{-27}$ kg | $4.3067\times10^{-20}$ | $\times1.833\,009\times10^{7}$ |
| §*Check*, display | $m_N+m_Ζ=4.0233\times10^{-27}$ kg | $7.375\times10^{-20}$ | |
| same | $\tfrac12(3m_\Lambda+m_\Sigma)=4.0468\times10^{-27}$ kg | $7.418\times10^{-20}$ | |
| §*Established, and recomputed* | $2256.9$ (MeV) versus $4.0468\times10^{-27}$ kg | $7.375\times10^{-20}$ versus $7.418\times10^{-20}$ | |
| table header | $m_{\mathrm{exp}}$ (kg) | $m_{\mathrm{exp}}$ | the column was never in kg |

## Three independent paths to the same number

1. From MeV: $1318\ \mathrm{MeV}\times3.267\,634\times10^{-29}=4.3067\times10^{-20}$.
2. From kg: $2.3495\times10^{-27}\ \mathrm{kg}\times1.833\,009\times10^{7}=4.3067\times10^{-20}$.

They agree to four figures, which is the check that the page's own two units for the same quantity were consistent
before the edit and stay consistent after it.

**The discrepancy survives because it is a ratio of masses.** $7.418/7.375=1.0058$ — the printed $0.58\%$ — and no
conversion factor can move it. The page's conclusion ("satisfied to better than one percent") is untouched.

**The header was wrong in the original.** It said "$m_{\mathrm{exp}}$ (kg)" over $1318$, $1192$, $1115$, $939$, which
are MeV. The migration deletes the parenthetical rather than correcting it to "MeV", because a unit column is what is
being removed; the values are now numbers of Planck masses and the header names the quantity only.

## The instrument, and the false positive it produced

The degree table `| $N(n,n_{\mathrm{dyn}})$ | $n_{\mathrm{dyn}}=0$ | …` was failing as a *unit header*: the sweep
extracted `\mathrm{dyn}` and found the **dyne** in it. `dyn` is a subscript label ("dynamical"), the same shape as the
`c_{\mathrm{s}}` correction of the eleventh session, which had been applied to prose hits but not to the header
extractor. The fix extends the existing rule to the header path: a `\mathrm{}`/`\text{}` group preceded by `_`, `^`
or `{` is a subscript and is skipped. This is the only false positive the session's pages produced, it was read and
named before the instrument was touched, and the corpus was re-measured on the new rule.

## Left alone

$I$, $Y$, $\tfrac12$, the entries $m_0,\alpha,\beta,\gamma$, the degree formula and its table of $1,8,10,27,28,35,\dots$,
the admissibility condition $n-m\equiv0\pmod3$, and the $0.58\%$ — all dimensionless.

## Sentences

Article: once, above §*The Baryon Octet*, whose table carries the first converted mass. Mirror: once, above §*the check*.

Sweep: nine zeros in both, sentence `once` in both, 28 and 17 review hits read and dismissed (they are the degree
counts). Gate: 0 hard — after the same subscript exemption was added to `migration_gate.py`, which had been failing the
file on `\mathrm{dyn}` in its own `TOKEN` rule while the sweep passed it.
