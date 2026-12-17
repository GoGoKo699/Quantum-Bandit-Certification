# Inputs, measurements, and physical costs

The result concerns certification of one **known null state** against an unknown fixed IID alternative whose reward is above a threshold. The model and error conventions are in [model.md](model.md), and the unrestricted converse is in [certification.md](certification.md). In the [bandit task](adaptive_regret.md) the learner receives the same known effect and does not receive the arm states or their spectra.

## What the tester receives

The tester has classical specifications of the finite-dimensional state $`\rho`$, the effect $`F`$, and the threshold $`r`$. It receives $`n`$ independent specimens from either $`\rho`$ or one fixed unknown state $`\sigma`$ satisfying $`\mathrm{Tr}(\sigma F)\ge r`$. The alternative can be chosen adversarially for the experiment, but the specimens conditional on that choice are IID. The theorem does not assume arbitrary correlated replacement sources.

Knowing $`\rho`$ is substantive input. Estimating an unknown arm state, choosing a good arm, or propagating uncertainty in a learned null is a separate task. A dense classical description of $`\rho`$ or $`F`$ can itself require order $`d^2`$ numbers when the Hilbert-space dimension is $`d`$. The certification theorem supplies no efficient tomography procedure or compact representation for an arbitrary such description.

The mixture of IID alternatives in [modular_mixtures.md](modular_mixtures.md) is a converse witness. It is a prior over a fixed source choice, shared across the entire block. It does not grant the tester access to its hidden phase parameter or describe a source that changes that parameter independently on every specimen.

## An attaining acquisition scheme

Write the known effect as

```math
F=\sum_{i=1}^{L} f_iP_i,
\qquad p_i=\mathrm{Tr}(\rho P_i).
```

Measure the spectral PVM $`\{P_i\}_{i=1}^{L}`$ on every specimen and retain its outcome. A classical empirical-distribution test then attains the exponent $`K`$. The [worked example](examples.md) gives a finite-confidence binary test; the general asymptotic construction is in [certification.md](certification.md).

For an effect with more than two eigenvalues, this is more informative than recording only a Bernoulli outcome from the two-effect measurement $`\{F,I-F\}`$. Randomizing spectral outcome $`i`$ to a Bernoulli variable with success probability $`f_i`$ preserves the reward mean but can discard the information needed to attain $`K`$. The distinction disappears for projector rewards, whose spectral statistics are already binary. This spectral-statistics distinction and the one-copy optimum are established by [Ng, §§II–III](https://arxiv.org/html/2609.40339v1).

The attaining scheme processes specimens sequentially. It needs one $`d`$-dimensional input register at a time, together with the apparatus for its PVM; it does not retain coherent memory between specimens. A straightforward implementation stores $`L`$ outcome counts using $`O(L\log(n+1))`$ classical bits, in addition to the input descriptions and numerical workspace. For a binary reward, one count suffices. The final output is one classical bit: accept or reject the null.

## Charged resources

| Resource | What is counted or supplied |
| --- | --- |
| Specimens | Every test uses $`n`$ actual supplied copies. There is no reuse of a measured specimen. |
| Data access | Direct specimen access is supplied. No QRAM, coherent state-preparation oracle, controlled unknown preparation, or inverse preparation is required. |
| Classical input | The descriptions of $`\rho`$, $`F`$, and $`r`$ are supplied; their size and processing cost are separate from copy complexity. |
| Acquiring the source | Preparing and delivering those specimens is a physical cost. The supplied-copy model does not bound source latency, preparation gates, or preparation energy. |
| Readout | The attaining protocol performs one spectral measurement of $`F`$ per copy. Its circuit cost depends on the actual implementation of $`F`$. |
| Storage | Sequential spectral readout needs one incoming quantum register and classical counts. A competing collective test may retain all $`n`$ registers and ancillary memory; its storage and coherence costs are additional resources. |
| Classical decision | Counts, numerical precision, and threshold or type-set processing must be implemented. The asymptotic theorem does not assert uniform numerical conditioning near a boundary. |
| Output | One binary certification decision is returned. No state description, reusable learned model, or list of optimal arms is produced. |

A generic dense effect is not automatically cheap to measure. Given a diagonalizing unitary $`U_F`$, one implementation applies $`U_F`$ and measures in a computational basis, grouping outcomes belonging to the same eigenspace. Constructing and compiling $`U_F`$ is a separate problem; for an arbitrary effect on $`m=\lceil\log_2d\rceil`$ qubits its cost need not be polynomial in $`m`$. A structured local effect may admit much cheaper readout. The statistical conclusion does not choose between those implementations or supply a hardware crossover.

No postselected successful branch is used by the attaining test. All specimens and all outcomes contribute to the decision. Source preparation, readout duration, classical processing, reset, and storage determine elapsed time and energy; equality of error exponents alone is not a bound on either.

## Finite precision and interpretation

The proofs use ideal source states and measurements. If the implemented single-copy measurement channel is within total variation error $`\varepsilon_{\rm meas}`$ uniformly on all input states, a hybrid argument bounds the change in either error probability after $`n`$ independent readouts by $`n\varepsilon_{\rm meas}`$. This additive bound does not preserve an exponentially small type-II error at a fixed implementation error. A claim about noisy hardware requires its actual noise model and a corresponding statistical analysis.

## Bandit sampling and memory

Every arm request returns one specimen and counts as one pull. The attaining policy keeps per-arm spectral counts in classical memory and solves an empirical KL index at each decision. It can discard a specimen as soon as the spectral measurement is complete. The converse allows arbitrary protected quantum storage and joint instruments with specimens from different arms. It still requires a classical request for each fresh independent specimen.

The bandit result compares leading regret at fixed instance. Physical storage time, state preparation, readout synthesis and index-computation time are separate costs. The [stopped experiment](adaptive_regret.md) uses a preallocated copy queue in the proof. The attaining learner needs no such queue.

## Certification with a menu of reward effects

The [incompatible-reward model](incompatible_rewards.md) supplies a fixed list of all canonical Pauli labels, which can be specified by the number of qubits, and a known bias threshold. No improving label is supplied. Its output is the same binary decision and every physical specimen is charged. The one-copy protocol uses a complete commuting partition of the nonidentity Paulis. Each measurement basis can be compiled from the commuting Pauli generators with known Clifford elimination; a dense all-to-all implementation uses polynomially many gates in the qubit count per basis readout, but the complete list of $`d+1`$ bases, the coverage of those settings, and any routing overhead are classical or physical resources. For each basis, the $`q`$ generator signs give the other commuting Pauli outcomes by classical multiplication.

For the Bell-pair protocol, acquire two copies; use one CNOT and one Hadamard per pair of corresponding qubits, measure all $`2q`$ output qubits, and record the basis label. Compute the Pauli-pair signs as fixed characters of that label (including known phases). A histogram of $`d^2`$ possible labels suffices, using at most order $`d^2\log(N+1)`$ classical bits for independent counters. Direct evaluation of every parity takes order $`d^2`$ character products per pair; using a histogram and fast binary Walsh--Hadamard transform instead costs order $`d^2\log d`$ transform operations after acquisition. Each pair needs two data registers of $`q`$ qubits, only one of which persists between the two specimen arrivals, and no coherence between pairs. The unrestricted matching test instead measures the Schur spectrum of all $`N`$ registers; neither its memory nor gate complexity is free.

The exponents concern an asymptotic in $`N`$ at fixed finite $`d`$ and bias. They alone do not give a dimension-uniform finite copy budget or end-to-end latency advantage; the tests pay the finite menu in the confidence prefactors, source preparation, delivery, measurement synthesis, classical evaluation and memory. The Bell-optimal dimension condition is sufficient; direct one-copy measurements can beat Bell's exponent in the small-bias, fixed-dimension regime. Fixed uncontrolled readout imperfections are not part of this ideal measurement theorem.
