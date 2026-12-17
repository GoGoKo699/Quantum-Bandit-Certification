# Certification when the improving reward is hidden

A single known reward effect admits the [spectral collapse](certification.md). That conclusion does not survive the replacement of a single reward halfspace by a union of incompatible reward halfspaces. The receiver below knows the entire menu of reward effects but is not told which one distinguishes the source from the reference. A two-copy Bell receiver can certify the entire menu at a strictly larger confidence exponent than any receiver that immediately measures each copy separately.

## Model and results

Let $`d=2^q`$, $`q\geq1`$, and let $`\mathcal P_*`$ consist of the $`d^2-1`$ nonidentity canonical Hermitian Pauli operators on $`q`$ qubits. The known null is $`\rho_0=I/d`$. For a fixed $`0\lt a\lt1`$, the alternative is the closed family

```math
\Lambda_a=\{\sigma:\max_{P\in\mathcal P_*}|\mathrm{Tr}(\sigma P)|\geq a\}.
```

Equivalently one of the known reward effects $`(I\pm P)/2`$ has mean at least $`(1+a)/2`$, above the null mean $`1/2`$. Which effect improves is not supplied. All specimens are independent copies of one fixed state, not a sequence of changing alternatives. The output is one binary decision. We retain the original project's convention: limit null-rejection probability to $`\alpha\in(0,1)`$ and minimize worst-case alternative acceptance probability $`\beta_N`$ at a hard budget of $`N`$ specimens. Define the optimal exponent per specimen by $`E=\lim_{N\to\infty} -\log\beta_N^*/N`$ when it exists. The limit fixes $`d,a,\alpha`$. Logs are natural.

Write $`K(x)=-\tfrac12\log(1-x^2)`$, the relative entropy from a fair sign to a sign of mean $`x`$. We compare three architectures, each allowed arbitrary classical history and parameter-independent controls:

| Receiver | Optimal confidence exponent per supplied copy |
| --- | --- |
| One-copy POVMs, adaptive, only classical records between specimens | $`E_1=K(a)/(d+1)`$ |
| Joint two-copy blocks, adaptive, only classical records between blocks | $`E_2=K(a^2)/2`$ in the sufficient region below |
| Unrestricted collective measurement | $`E_\infty=K(a)`$ |

The exact pair region is

```math
d\geq \frac{8(1+a^2)^2}{a^2(1-a^2)^2}.
```

For every $`d,a`$ the repeated Bell receiver achieves the exponent $`K(a^2)/2`$, and the one-copy receiver can also be used in pairs. In the sufficient region Bell sampling is optimal even among arbitrary history-dependent two-copy POVMs. At fixed nonzero bias, the region holds for all sufficiently large dimensions. The collective/one-copy exponent ratio is exactly $`d+1`$, and in the pair region the pair/one-copy ratio is

```math
\frac{E_2}{E_1}=\frac{(d+1)K(a^2)}{2K(a)}.
```

These are confidence exponents with the instance fixed, not uniform small-bias or fixed-error growing-dimension copy laws. The region is sufficient, not the location of an exact crossover at finite dimension. Indeed at fixed $`d`$ and sufficiently small $`a`$, the one-copy exponent exceeds the Bell exponent. In that regime Bell sampling cannot be optimal among pair-block receivers. No new unknown-arm regret guarantee with hidden rewards is asserted.

## One copy: pointwise likelihood bound

The hard alternatives are the $`2(d^2-1)`$ full-rank states

```math
\sigma_{P,s}=\frac{I+s aP}{d},\qquad P\in\mathcal P_*,\quad s\in\{-1,+1\}.
```

In a given history-dependent single-copy measurement, let $`M_y`$ be the POVM effect for the observed outcome. A nonzero effect has positive null probability. Put $`\tau_y=M_y/\mathrm{Tr}M_y`$ and $`m_P=\mathrm{Tr}(\tau_yP)`$. The conditional likelihood ratio of alternative to null is

```math
R_{P,s}=\frac{\mathrm{Tr}(M_y\sigma_{P,s})}{\mathrm{Tr}(M_y\rho_0)}=1+s a m_P.
```

The argument also allows a general outcome space: take the density of the operator-valued measure with respect to its trace measure, which exists in finite dimension, and normalize it to trace one. The hard alternatives dominate the null by the positive constant $`1-a`$. Every conditional likelihood ratio is thus well defined on null support.

Opposite signs give the mean log ratio of null to alternative. Convexity of $`-\log(1-a^2 t)`$ on $`0\leq t\leq1`$ implies

```math
-\tfrac12\log(1-a^2m_P^2)\leq m_P^2K(a).
```

Pauli orthogonality gives

```math
\sum_{P\in\mathcal P_*}m_P^2=d\,\mathrm{Tr}(\tau_y^2)-1\leq d-1.
```

Consequently the average of $`-\log R_{P,s}`$ over the hard family is at most $`K(a)/(d+1)`$ **on each observed outcome**, at every history. For a complete transcript $`z`$, let $`p_j(z)/p_0(z)`$ be its likelihood ratio for hard alternative $`j=(P,s)`$. The chain rule for likelihoods sums the conditional log ratios; classical randomness and the policy choices can be included in the transcript because their conditional laws given past outcomes are hypothesis independent. The geometric mean of the complete ratios is therefore at least $`\exp[-NK(a)/(d+1)]`$. Their arithmetic mean is at least as large. Integrating over the null-acceptance event (or weighting by a randomized acceptance rule) gives the exact finite confidence bound

```math
\boxed{\beta_N\geq(1-\alpha)\exp[-NK(a)/(d+1)].}
```

No swap of a minimax and a measurement-dependent optimization is needed. The test cannot adaptively learn which alternative is better without paying for outcomes in the histories where the null is true. This strong converse forces null acceptance to vanish if the worst-case rate exceeds the claimed value.

### Achieving the one-copy rate

Partition the nonidentity Paulis into $`d+1`$ commuting families, each of size $`d-1`$. The usual stabilizer mutually unbiased bases give this partition. To see its structure, identify the Pauli labels with pairs in $`\mathbb F_d^2`$, using the absolute field trace of the binary symplectic pairing for commutation. The $`d`$ lines of finite slope and the vertical line meet only at the zero vector and are each isotropic; simultaneous measurement of the $`q`$ independent Pauli generators of any one line reads all of its characters. A Clifford basis change followed by computational-basis readout performs the measurement. Allocate equal fractions of copies to these families.

Each Pauli is measured directly on $`N/(d+1)+O(1)`$ specimens. The sufficient statistic for each Pauli is its average sign. Accept the null when every empirical mean has magnitude at most $`\zeta_N`$, where $`\zeta_N\downarrow0`$ slowly enough that $`N\zeta_N^2\to\infty`$. Under the null every tested sign is fair; a union bound over the fixed finite menu gives null acceptance tending to one. Under any alternative, at least one measured Pauli has absolute mean at least $`a`$. Its binomial type bound supplies a uniform exponent tending to $`K(a)`$ per direct measurement as $`\zeta_N\downarrow0`$. Explicitly, the infimum of the binary relative entropy from a mean in $`[-\zeta_N,\zeta_N]`$ to an alternative mean of magnitude at least $`a`$ tends to $`K(a)`$. Endpoints of unit magnitude cannot pass this test once $`\zeta_N\lt1`$. This attains $`E_1`$.

## Two copies: a Bell receiver

Although the single Pauli operators do not commute, their pair correlations do:

```math
[P\otimes P,Q\otimes Q]=0\qquad(P,Q\in\mathcal P_*).
```

Measure the tensor product of the ordinary two-qubit Bell bases on corresponding qubits of two independently acquired specimens. The classical Bell label gives every $`P\otimes P`$ sign, with known Pauli phase conventions. Under any fixed IID source,

```math
\mathrm{Tr}(\sigma^{\otimes2}(P\otimes P))=[\mathrm{Tr}(\sigma P)]^2.
```

Under the null each sign is fair, whereas at least one sign has mean at least $`a^2`$ under the alternative. Repeat on independent pairs and accept when all empirical means lie near zero. The same binary type argument as above yields a worst-case rate $`K(a^2)`$ per pair. On the hard alternatives the full Bell-record likelihood ratio equals $`1+a^2 e_P`$ with $`e_P=\pm1`$ the recorded correlation eigenvalue: each Bell vector has maximally mixed individual marginals, so single-copy Pauli terms do not contribute. The binary Stein converse on that hard alternative gives the matching exponent for this Bell protocol.

This receiver uses two specimens and a fixed transversal Bell readout, not a state-preparation inverse. Its score does not require knowing which sign of the bias improves the reward. Bell sampling itself is an [established Pauli-learning primitive](../references/RELATED_WORK.md#hidden-improving-reward-and-pauli-learning). The next result characterizes its optimality for a stated regime of the uniform certification problem.

## When the Bell receiver is optimal among adaptive pairs

A history-dependent pair measurement has normalized nonzero outcome effects $`\tau=M_y/\mathrm{Tr}M_y`$ on the two-copy space. Write

```math
x_P=\mathrm{Tr}[\tau(P\otimes I+I\otimes P)],\qquad
 y_P=\mathrm{Tr}[\tau(P\otimes P)].
```

For the hard alternatives the conditional likelihood ratios are $`R_{P,s}=1+s a x_P+a^2y_P`$, strictly positive. Average the two log ratios:

```math
-\tfrac12\log(R_{P,+}R_{P,-})
=-\log(1+a^2y_P)-\tfrac12\log\left(1-\frac{a^2x_P^2}{(1+a^2y_P)^2}\right).
```

The observables $`P\otimes I`$ and $`I\otimes P`$ commute. Their joint outcomes show $`|x_P|\leq1+y_P`$ by bounding the imbalance of the two equal-sign outcomes by their total probability. In particular

```math
(1+a^2y_P)^2-a^2x_P^2\geq(1-a^2)(1-a^2y_P^2)\geq(1-a^2)^2.
```

The second log term in the pair-average expression is therefore at most $`a^2x_P^2/[2(1-a^2)^2]`$, using $`-\log(1-u)\leq u/(1-u)`$ for $`0\leq u\lt1`$. The first term admits a strengthened chord bound because $`g(y)=-\log(1+a^2y)`$ has $`g''(y)\geq a^4/(1+a^2)^2`$ on its entire domain:

```math
-\log(1+a^2y)\leq K(a^2)-\mathrm{atanh}(a^2)y
 -\frac{a^4}{2(1+a^2)^2}(1-y^2),\qquad -1\leq y\leq1.
```

One can derive this by subtracting the quadratic with constant second derivative $`a^4/(1+a^2)^2`$ before bounding by the endpoint chord. The negative last term favors sharp Bell correlations. We now compare it with the possible gain from the single-register bias $`x_P`$.

### Bell correlations limit marginal information

For every normalized positive pair effect, including nondiagonal and mixed ones, the following tradeoff holds:

```math
\boxed{\sum_{P\in\mathcal P_*}x_P^2\leq \frac{8}{d}\sum_{P\in\mathcal P_*}(1-y_P^2).}
```

Let $`u_b`$ denote the diagonal populations of $`\tau`$ in the complete Bell basis. The Pauli-pair eigenvalue table consists of the orthogonal characters on the Pauli label space, up to fixed signs. Orthogonality also follows from Hilbert--Schmidt orthogonality of $`P\otimes P`$, which span the complete diagonal algebra in that basis. Hence, including the identity with $`y_I=1`$,

```math
\sum_P y_P^2=d^2\sum_b u_b^2.
```

Define $`t=1-\max_b u_b`$. Since $`\sum_bu_b^2\leq\max_bu_b`$, one has $`t\leq1-\sum_bu_b^2`$. A pure Bell vector $`|b_*\rangle`$ of maximal population has squared fidelity $`1-t`$ to $`\tau`$ and both of its reduced states equal $`I/d`$. The fidelity--trace-distance inequality and partial-trace contractivity give

```math
\|\tau_i-I/d\|_1\leq2\sqrt t,\qquad i=1,2.
```

For a traceless Hermitian matrix $`\Delta`$, the positive and negative eigenvalue magnitudes each sum to $`\|\Delta\|_1/2`$. Their squared sums are each at most that value squared, so $`\|\Delta\|_2^2\leq\|\Delta\|_1^2/2`$, where $`\|\cdot\|_2`$ is the Hilbert--Schmidt norm. Taking $`\Delta_i=\tau_i-I/d`$ yields $`\|\Delta_i\|_2^2\leq2t`$. Apply Pauli Parseval to the sum of the two marginals:

```math
\begin{aligned}
\sum_{P\in\mathcal P_*}x_P^2
&=d\|\Delta_1+\Delta_2\|_2^2\leq8dt\\
&\leq8d\left(1-\sum_bu_b^2\right)
=\frac8d\sum_{P\in\mathcal P_*}(1-y_P^2).
\end{aligned}
```

This is the key constraint: an outcome that simultaneously preserves many sharp pair correlations has little single-register information. The bound does not assume that the POVM uses Bell effects.

### Finite-confidence pair converse

Combining the log and tradeoff bounds gives, in the stated sufficient dimension region, on each realized outcome

```math
\frac{1}{2(d^2-1)}\sum_{P,s}-\log R_{P,s}
\leq K(a^2)-\mathrm{atanh}(a^2)\overline y,
\qquad \overline y=\frac{\sum_P y_P}{d^2-1}.
```

Here the sums in the averages are over nonidentity Paulis. The positive correction from $`x_P^2`$ is canceled by the chord-gap sum as soon as

```math
\frac{8}{d}\frac{a^2}{2(1-a^2)^2}\leq\frac{a^4}{2(1+a^2)^2}.
```

The term $`\overline y`$ need not vanish on every outcome. Under the null, conditional on any past history, the fresh pair has state $`I/d^2`$; weighting the normalized effects by their null probabilities averages them to $`I/d^2`$. Thus $`\overline y`$ has conditional mean zero, and its magnitude is bounded by one, regardless of the choice of adaptive POVM. The sum over $`L`$ pairs is a bounded martingale-difference sum. For a positive slack $`\delta`$, the probability under the null that this sum is below $`-L\delta/\mathrm{atanh}(a^2)`$ is at most $`\exp[-L\delta^2/(2\mathrm{atanh}^2(a^2))]`$ by Azuma's inequality.

On the complementary transcript event the hard-family average of the complete null-to-alternative log likelihood ratios is at most $`L[K(a^2)+\delta]`$. As in the one-copy converse, arithmetic mean dominates geometric mean for the alternative-to-null likelihood ratios. Integrate over the null-acceptance event intersected with the complementary event. This gives

```math
\boxed{\beta_{2L}\geq\exp[-L(K(a^2)+\delta)]
\left[1-\alpha-\exp\left(-\frac{L\delta^2}{2\mathrm{atanh}^2(a^2)}\right)\right]_+.}
```

For any fixed positive slack this is a uniform finite-confidence bound. Sending $`L\to\infty`$ and then the slack to zero proves the upper bound $`E_2\leq K(a^2)/2`$, matching the Bell receiver. The same bound forces vanishing null acceptance for any strictly larger rate. Allowing a final singleton does not affect the exponent: grant a full pair and discard one specimen.

A weaker bound valid for all dimensions follows without the Bell tradeoff: marginal Parseval gives $`\sum_P x_P^2\leq4(d-1)`$. Dropping the chord gap and applying the same martingale argument yields

```math
\limsup_{N\to\infty}-\frac{\log\beta_N^*}{N}
\leq\frac12\left(K(a^2)+\frac{2a^2}{(1-a^2)^2(d+1)}\right)
```

for adaptive pairs, additionally bounded by the collective optimum. Neither bound claims a sharp finite-dimension crossover outside the optimal Bell regime.

## Unrestricted collective measurement

For every alternative, at least one Pauli spectral readout has bias of magnitude at least $`a`$. Data processing of quantum relative entropy therefore gives $`D(I/d\Vert\sigma)\geq K(a)`$. On the hard states this is equality, since they have eigenvalues $`(1\pm a)/d`$ with equal multiplicities. The binary quantum Stein converse for one hard state gives an upper bound of $`K(a)`$ for every collective test at fixed allowed Type-I error.

The matching common test uses the [Keyl--Werner spectrum measurement](https://arxiv.org/abs/quant-ph/0102027). Its Young-diagram outcome $`\lambda`$ on $`N`$ copies has at most $`d`$ rows. Its normalized row lengths estimate the ordered spectrum of the input state. The Schur--Weyl dimension bound gives a polynomial prefactor in $`N`$ (for fixed $`d`$) times $`\exp[-ND(\lambda/N\Vert\operatorname{spec}\sigma)]`$, uniformly in the spectrum. One way to obtain the bound is to use the Schur polynomial expression for each probability: the Weyl module has polynomial dimension at fixed $`d`$, its monomials on ordered eigenvalues are bounded by the highest weight monomial, and the symmetric-group module dimension is at most $`\exp[NH(\lambda/N)]`$. Zero eigenvalues obey the same bound by continuity, with impossible outcomes interpreted as probability zero.

Accept when $`\lambda/N`$ is within a shrinking neighborhood of the uniform spectrum. At the null the same type bound and Pinsker's inequality show acceptance tending to one for a sufficiently slow shrinkage (for instance radius $`N^{-1/4}`$). For the closed alternative family, the set of possible sorted spectra is compact. The infimum of $`D(\lambda/N\Vert\operatorname{spec}\sigma)`$ on the acceptance region has limit inferior at least $`K(a)`$: take a convergent subsequence of approximate minimizers, and use lower semicontinuity of relative entropy and the previously established bound on $`D(I/d\Vert\sigma)`$. There are only polynomially many Young diagrams at fixed $`d`$. The total alternative acceptance probability therefore has exponent at least $`K(a)`$. This matches the unrestricted converse without a supplied eigenbasis. The spectrum measurement itself is inherited, not a new estimator.

## Consequences and resources

For example at $`a=1/2`$ and $`d=128`$, the sufficient exact pair threshold holds because its right-hand side is below 89. The three rates in nats per copy are approximately 0.001115, 0.016135 and 0.143841. A one-copy receiver pays for the unknown improving Pauli by spreading acquisitions across incompatible commuting families. Bell pairs remove that penalty by accessing squared expectations of every Pauli at once; the cost is the quadratic bias conversion and two charged copies. A collective spectrum receiver uses still more coherent storage and recovers the full rate. The [resource account](resources.md#certification-with-a-menu-of-reward-effects) specifies gates, records and caveats, including the generally nonuniform dependence on dimension of the finite-confidence prefactors.

The result gives a precise boundary to the known-reward collapse: the union of halfspaces cannot be represented as the old one-effect halfspace. The earlier spectral certificate, finite-block equality and adaptive regret remain exact on their original model. See [related work](../references/RELATED_WORK.md#hidden-improving-reward-and-pauli-learning) for inherited Pauli-learning and spectrum-estimation methods; [finite verification](../verification/README.md#incompatible-reward-checks) exercises the controlling inequalities.
