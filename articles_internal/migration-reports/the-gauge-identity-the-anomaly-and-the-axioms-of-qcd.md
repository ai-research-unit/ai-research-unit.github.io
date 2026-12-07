# the-gauge-identity-the-anomaly-and-the-axioms-of-qcd

Class A, 10 units, and the first page in the queue with a **unit that is a product of two things**: the neutron
electric dipole moment, printed as $e\cdot\mathrm{cm}$.

## Values

| where | printed | replaced by | arithmetic |
|---|---|---|---|
| §*Witten–Veneziano* | $f_\pi=92$ MeV | $3.0062\times10^{-21}$ | $\times3.267\,634\times10^{-23}$ |
| same | $\chi_t\approx(180\ \mathrm{MeV})^4$ | $1.1968\times10^{-81}$ | $(5.8817\times10^{-21})^4$ |
| same | $m_{\eta'}\approx950$ MeV | $3.1043\times10^{-20}$ | |
| same | $958$ MeV | $3.1304\times10^{-20}$ | |
| §*The bound* | $3\times10^{-16}\ e\cdot\mathrm{cm}$ | $2.5234\times10^{15}$ | $8.412\times10^{30}$ per $e\cdot\mathrm{cm}$ |
| same | $1.8\times10^{-26}\ e\cdot\mathrm{cm}$ | $1.5140\times10^{5}$ | |
| §*The $\eta'$ check* | $950$ and $958$ MeV | the same two | |
| §*The theta check* | both $e\cdot\mathrm{cm}$ values | the same two | |
| mirror §3 | $(180\ \mathrm{MeV})^4$, $950$, $958$ | the same three | |

## $e\cdot\mathrm{cm}$: charge times length, both converted

$1\ e\cdot\mathrm{cm}$ is the elementary charge times a centimetre, and in Planck units it is
$0.034\,079\times2.468\,312\times10^{32}=8.412\times10^{30}$ — charge in Planck charges ($1\ \mathrm C=2.127\,073
\times10^{17}q_P$, so $e=0.034\,079\,5\,q_P$), length in Planck lengths ($1\ \mathrm{cm}=2.468\,312\times10^{32}$).
Both factors move, which is why the number is $10^{30}$ and not $10^{-16}$: the *unit* is enormous in Planck units even
though the *dipole moment* is tiny.

The page's arithmetic is a ratio and survives: $1.5140\times10^{5}/2.5234\times10^{15}=6.0\times10^{-11}$, the same
$6\times10^{-11}$ that $1.8\times10^{-26}/3\times10^{-16}$ gives.

## A defect the migration exposes, and does not repair

The page calls the $\eta'$ relation "the category's one quantitative success", and states that with $f_\pi=92$ MeV and
$\chi_t=(180\ \mathrm{MeV})^4$ it gives $m_{\eta'}\approx950$ MeV. **It does not.** The relation
$m_{\eta'}^2=(2N_f/f_\pi^2)\chi_t$ with $N_f=3$, $f_\pi=92$ and $\chi_t=180^4$ gives
$\sqrt{6}\cdot180^{2}/92=862.6$ MeV, i.e. $2.8188\times10^{-20}$ — $9.2\%$ below the $950$ printed. The printed $950$
requires $\chi_t^{1/4}=188.9$ MeV. So either the susceptibility or the mass is misquoted, and the sentence's "ten per
cent agreement" is then measuring the discrepancy of the *wrong* pairing ($950$ against $958$ is $0.8\%$, while the
formula's own answer is $10\%$ below the measurement).

Converted, the page now reads: with $f_\pi=3.0062\times10^{-21}$ and $\chi_t=1.1968\times10^{-81}$ the relation gives
$3.1043\times10^{-20}$ against the measured $3.1304\times10^{-20}$. The ratio is unchanged. Repairing it means
changing $180\to189$ or $950\to863$, which is an authorial edit; logged here, not made.

## An unmatched `$` the gate found

The three-gluon identity was written

    $k^{\imath}\Gamma^{3g}_{\imath\jmath\rho}
    =g_sf_{abc}[\Pi(k_2)-\Pi(k_3)]$, with ...

— one `$`, two lines. No renderer treats a span that crosses a newline as math, so the reader saw the LaTeX. It is now
one line, and it is the only one of the **163 such lines in 56 files** that this session's audit looked at; see the
runbook's new §*Unbalanced inline math*.

## Left alone

$\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$, $\alpha_s^4$, $N_f=3$, $N_c=3$, the Adler–Bardeen rate
$\pi^0\to2\gamma$, the eight orders of magnitude, $|\bar\theta|<10^{-10}$, and every $g_s$ vertex.

## Sentences

Article: once, after the Witten–Veneziano display and above the first converted value. Mirror: once, inside §3's
sentence, before the converted $\chi_t$.

Sweep and gate: nine zeros and 0 hard in both, sentence `once` in both.
