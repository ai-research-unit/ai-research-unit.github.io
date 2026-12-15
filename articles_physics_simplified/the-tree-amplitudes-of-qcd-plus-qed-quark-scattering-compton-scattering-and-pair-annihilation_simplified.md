# __The Tree Amplitudes of QCD+QED: Quark Scattering, Compton Scattering and Pair Annihilation (simplified)__

----> <a href="../articles_physics/the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Tree amplitudes in QCD+QED are sums of exchange or annihilation diagrams whose colour factor from $T_{a},f_{abc}$ and charge factor from $Q_\psi,e$ factorise; there is no photon self-vertex, no mixed vertex, and no weak or scalar diagram.

## The Load-Bearing Ideas

### 1. Quark–quark scattering
For $q_f q_{f'}\to q_f q_{f'}$ the $t$-channel amplitude has coefficient
$$
\frac{i}{t}\left[g_s^2T_{a,i'i}T_{a,j'j}+e^2Q_fQ_{f'}\delta_{i'i}\delta_{j'j}\right].
$$
After colour averaging the gluon and photon terms do not interfere (the mixed trace $\sum_i T_{a,ii}=0$); the gluon term gives $C_F=\tfrac43$ in the singlet channel. For identical quarks a $u$-channel diagram is added with Fermi minus sign and colour indices crossed.

### 2. Compton scattering
For $\gamma(k)+q_f(p)\to\gamma(k')+q_f(p')$ there are $s$- and $u$-channel quark exchanges (no $t$-channel, no contact term):
$$
\mathcal M=(-ieQ_f)^2\bar u(p')\left[
\not\!\epsilon'^*\frac{\not\!p+\not\!k+m_f}{(p+k)^2-m_f^2}\not\!\epsilon
+\not\!\epsilon\frac{\not\!p-\not\!k'+m_f}{(p-k')^2-m_f^2}\not\!\epsilon'^*
\right]u(p),
$$
with colour $\delta_{ij}$. Massless spin-average gives
$$
\overline{|\mathcal M|^2}=2e^4Q_f^2\left(\frac{p\cdot k}{p\cdot k'}+\frac{p\cdot k'}{p\cdot k}\right).
$$
For $g q\to g q$, the two diagrams carry $(T_{a}T_{b})_{ij}$ and $(T_{b}T_{a})_{ij}$; there is no three-gluon $s$-channel in $gq\to gq$ because the initial state has net colour.

### 3. Pair annihilation
- $q\bar q\to\gamma\gamma$: $t$- and $u$-channel quark exchange only, amplitude $\propto e^2Q_f^2$, colour $\delta_{ij}$.
- $q\bar q\to gg$: $t$- and $u$-channel quark exchange (*$g_s^2$*, factors $(T_{a}T_{b})_{ij}$, $(T_{b}T_{a})_{ij}$) plus an $s$-channel gluon via the three-gluon vertex (*$g_s^2$*, factor $f_{abc}T_{c,ij}$); the sum is gauge invariant and carries $C_A$ terms.
- $q\bar q\to g\gamma$: only $t$- and $u$-channel quark exchanges, amplitude $\propto g_s eQ_fT_{a,ij}$, colour-averaged factor $C_F=\tfrac43$.
- $e_{+}e_{-}\to\mu_{+}\mu_{-}$: photon $s$-channel only, $\overline{|\mathcal M|^2}=2e^4(t^2+u^2)/s^2$; no gluon channel because leptons are colour singlets.

### 4. Order counting and trace checks
Orders: $q\bar q\to\gamma$ ($e$), $\to g$ ($g_s$), $\to g\gamma$ ($g_se$), $\to\gamma\gamma$ ($e^2$), $\to gg$ ($g_s^2$); $e_{+}e_{-}\to\mu_{+}\mu_{-}$ ($e^2$); Compton ($e^2$). Key traces: $\mathrm{Tr}(T_{a})=0$, $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, $\sum_\psi N_cQ_\psi^2=8$.

### 5. Absence checks
No photon self-vertex, no mixed photon–gluon vertex, no $W/Z$, no scalar exchange, no CKM factor, no neutrino leg.


### 6. Additional review points
- Quark scattering receives both gluon exchange with colour factor $T_{a}T_{a}$ and photon exchange with charge factor $Q_fQ_{f'}$.
- Compton scattering is the gauge-invariant sum of two photon attachments to the fermion line and scales as $e^2Q_f^2$.
- Colour-singlet and octet channels are separated by the Fierz identity for $T_{a,ij}T_{a,kl}$.
- Pair annihilation into two photons has no gluon exchange; annihilation into two gluons has colour factor $\mathrm{Tr}(T_{a}T_{b})$ and no photon exchange.
- Mixed final states with one photon and one gluon carry the product of an electric charge and a colour generator.

### Why this article is longer than a bare definition

The full article writes the tree diagrams, the colour and charge factors, the Fierz decomposition, and the Ward identity for Compton scattering, and shows how every amplitude reduces to QCD or QED when one coupling is deleted.


### 7. Key checks and limits

**Derivation snapshot.** Quark–quark scattering receives a gluon-exchange diagram with colour factor $T_{a,ij}T_{a,kl}$ and a photon-exchange diagram with charge factor $Q_fQ_{f'}$; the two add incoherently after squaring when the final states are distinguished by colour or charge, and their interference is absent at tree level for different exchanged bosons. Quark–antiquark scattering has both $s$-channel annihilation and $t$-channel exchange diagrams; the colour factors reduce via $T_{a,ij}T_{a,kl}$ and the identity $T_{a,ij}T_{a,kl}=\tfrac12(\delta_{il}\delta_{jk}-\tfrac1{N_c}\delta_{ij}\delta_{kl})$, separating colour-singlet and octet channels.

**Counting check.** Quark–quark scattering has gluon exchange with colour factor $T_{a}T_{a}$ and photon exchange with $Q_fQ_{f'}$. Compton scattering has two photon attachments and charge factor $e^2Q_f^2$.

**Limit check.** Delete the photon: the purely colour amplitudes reduce to QCD tree amplitudes. Delete the gluon: the QED Compton, annihilation, and scattering amplitudes remain for the charged species.


**Place in the category.** The amplitudes use The Feynman Rules and feed The Chain of QCD+QED and The Applications of QCD+QED. The mixed loop completion is in The Mixed One-Loop Contributions. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
Quark–quark scattering combines $t$-channel gluon and photon exchange, which add incoherently after colour averaging. Compton scattering on a quark has $s$- and $u$-channel quark exchanges with amplitude $\propto e^2Q_f^2$, and its gluon analogue carries colour factors $(T_{a}T_{b})$ and $(T_{b}T_{a})$. Pair annihilation to two photons has only the crossed quark diagrams, while annihilation to two gluons adds an $s$-channel three-gluon diagram required by gauge invariance. Annihilation to a gluon plus a photon has amplitude $\propto g_seQ_fT_{a}$, and lepton pair annihilation is pure photon exchange. No weak, scalar, neutrino or CKM amplitude exists.

## The One-Sentence Version
Tree amplitudes are exchange and annihilation sums with factorised colour and charge factors, including gluon + photon and gluon + gluon final states, but no weak, scalar or mixed-vertex diagram.

## What This Simplification Omits
The full spinor algebra, the explicit squared-amplitude expressions for every process, the discussion of interference and identical-particle signs, and the gauge-invariance argument for $q\bar q\to gg$ are compressed. The full article states each amplitude and its coupling order.
