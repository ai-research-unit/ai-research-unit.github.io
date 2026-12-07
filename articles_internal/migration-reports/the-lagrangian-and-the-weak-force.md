# the-lagrangian-and-the-weak-force

Class A, 12 units. The page is a *derivation*, so its numbers are two constants and two checks, not a table.

## Values

| where | printed | replaced by | arithmetic |
|---|---|---|---|
| §*The content*, symbols | $M_W=80.378$ GeV | $2.6265\times10^{-18}$ | $\times3.267\,634\times10^{-20}$ |
| same | $G_F=11.6638\ \mathrm{TeV}^{-2}$ | $1.0924\times10^{34}$ | $1\ \mathrm{TeV}=3.267\,634\times10^{-17}$ |
| §*The contact is a limit* | $99.9$ MeV | $3.2644\times10^{-21}$ | |
| §*The coefficient* | $\Gamma=3.01\times10^{-10}$ eV | $9.8356\times10^{-39}$ | |
| same | $\tau_{\imath}=2.187\ \mu$s | $1.6180\times10^{37}$ | $\times7.399\,816\times10^{42}$ |
| same | measured $2.197\ \mu$s | $1.6256\times10^{37}$ | |
| notation table | $G_F=1.166\times10^{-5}\ \mathrm{GeV}^{-2}$ | $1.0920\times10^{34}$ | |
| mirror §1 | $M_W=1.2878\times10^{-8}$ **J** | $2.6265\times10^{-18}$ | see below |
| mirror §2, §3 | $99.9$ MeV, twice | $3.2644\times10^{-21}$ | |

## The mirror had already been migrated — to joules

`the-lagrangian-and-the-weak-force_simplified.md` carried **$M_W=1.2878\times10^{-8}$ J** before this session: an earlier
pass converted $80.378$ GeV to SI joules and left the `J`. It is a dimensionful number with a dimensionful unit, i.e.
exactly what the migration forbids, and it is also *inconsistent with its own article*, which still had GeV. The value
is right in SI ($80.378\times10^{9}\times1.602\,177\times10^{-19}=1.2878\times10^{-8}$ J) and wrong for this corpus in
both directions. It is now $2.6265\times10^{-18}$, and the article and mirror agree.

**A pair migrated on one side only, in the wrong system.** The value arrived in commit `d4184367a`, before this
session's queue; the article beside it still read GeV. The sweep does flag it — `bare 8: J`, a number followed by a
unit word outside math — so it was visible in every sweep of the last two sessions and was never opened, because the
sweep reports a count and a line, not a pair. The lesson for the queue is the one the runbook now states: a `bare` hit
in a *mirror* means the mirror and its article disagree, and the article is the authority.

## The two constants are consistent, and the check closes

$11.6638\ \mathrm{TeV}^{-2}$ and $1.166\times10^{-5}\ \mathrm{GeV}^{-2}$ are the same $G_F$ ($1\ \mathrm{GeV}^{-2}=
10^{6}\ \mathrm{TeV}^{-2}$); converted they give $1.0924\times10^{34}$ and $1.0920\times10^{34}$, a $4\times10^{-4}$
difference that is the printed rounding and is left as printed.

The muon-rate check is the page's own: $\Gamma=G_F^2m_\mu^5/(192\pi^3)$ with the converted $G_F$ and $m_\mu=
3.4526\times10^{-21}$ gives $9.83\times10^{-39}$ against the converted $3.01\times10^{-10}$ eV $=9.8356\times10^{-39}$ —
the same number by two routes. And $\Gamma\tau=9.8356\times10^{-39}\times1.6256\times10^{37}=0.1599=1/2\pi$: in
$h$-based Planck units the relation $\Gamma=1/\tau$ carries the $2\pi$, which is the same $2\pi$ the runbook's
inverse-length rule carries. The page states no such relation in one symbol, so nothing is added.

## Left alone

$g$, $g^2/(8M_W^2)$, $k^2/M_W^2$, $1.55\times10^{-6}$ (a ratio), $m_\mu^5$, $192\pi^3$, the $0.44\%$, the projector
$P_L$, the factor sixteen, $4\pi M_W/g$ (now written $4\pi\,M_W/g$ for the gate), and $\mathcal O(\partial^2/M_W^2)$.

## Sentences

Article: once, above §*The content*'s $W$ line, the first converted value. Mirror: once, above §*Symbols*.

Sweep and gate: nine zeros and 0 hard in both, sentence `once` in both.
