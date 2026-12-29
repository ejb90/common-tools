# Uncertainty quantification

Uncertainty quantification (UQ) estimates how uncertain inputs or model assumptions affect reported simulation results. It complements [numerical verification](verification.md), which checks discretisation and solver error, and [campaign planning](campaign.md), which organises runs. Use these methods when input ranges, variability, calibration or competing objectives affect the conclusions.

## Choose an analysis

| Method | Type | Use case | More links |
| --- | --- | --- | --- |
| Uncertainty propagation | <span class="tool-badge method-propagation">Propagation</span> | Estimate output ranges, quantiles or probabilities from defined input distributions. | [OpenTURNS](https://openturns.github.io/openturns/latest/) · [Chaospy](https://chaospy.readthedocs.io/en/master/) |
| Global sensitivity analysis | <span class="tool-badge method-sensitivity">Sensitivity</span> | Rank inputs by their effect on output variation, including interactions where supported. | [SALib basics](https://salib.readthedocs.io/en/latest/user_guide/basics.html) · [UQpy sensitivity](https://uqpyproject.readthedocs.io/en/stable/sensitivity/index.html) |
| Parameter estimation | <span class="tool-badge method-estimation">Calibration</span> | Fit model parameters to observations and assess fit and parameter uncertainty. Bayesian approaches use posterior sampling. | [Dakota](https://snl-dakota.github.io/) · [UQpy inference](https://uqpyproject.readthedocs.io/en/stable/inference/index.html) · [emcee](https://emcee.readthedocs.io/en/stable/) |
| Design of experiments | <span class="tool-badge method-design">Study design</span> | Select informative cases for model fitting, sensitivity studies or response-surface construction. | [Dakota manuals](https://dakota.sandia.gov/manuals/) |
| Simulation optimisation | <span class="tool-badge method-optimization">Optimization</span> | Minimise or maximise one or more objectives under constraints; multi-objective methods expose trade-offs as a Pareto set. | [pymoo getting started](https://pymoo.org/getting_started/part_1.html) · [Dakota](https://snl-dakota.github.io/) |

State the output metric, input distributions or bounds, dependencies between inputs, and assumptions before selecting a method. A parameter range is not a probability distribution: use a distribution only when evidence supports it. Keep numerical error and measurement uncertainty visible alongside input uncertainty.

## Select a tool

| Tool | Type | Use case | More links |
| --- | --- | --- | --- |
| [SALib](https://salib.readthedocs.io/en/latest/) | <span class="tool-badge tool-sensitivity">Sensitivity library</span> | Run Python sensitivity analyses such as Morris, Sobol and FAST on a model evaluated separately. SALib provides sampling and analysis functions, not a solver interface. | [Basics](https://salib.readthedocs.io/en/latest/user_guide/basics.html) |
| [Dakota](https://snl-dakota.github.io/) | <span class="tool-badge tool-study">Simulation study toolkit</span> | Connect a black-box analysis code to UQ, sensitivity, parameter estimation, optimisation or design-of-experiments methods. | [Manuals](https://dakota.sandia.gov/manuals/) · [Examples](https://github.com/snl-dakota/dakota-examples) |
| [OpenTURNS](https://openturns.github.io/openturns/latest/) | <span class="tool-badge tool-uq">UQ library</span> | Model probability distributions and propagate uncertainty through simulation codes; also supports sensitivity, reliability and metamodels. | [Common use cases](https://openturns.github.io/openturns/latest/usecases/usecases.html) · [Examples](https://openturns.github.io/openturns/latest/examples/examples.html) |
| [Chaospy](https://chaospy.readthedocs.io/en/master/) | <span class="tool-badge tool-uq">UQ library</span> | Build distributions, sampling and quadrature workflows, including polynomial chaos expansions in Python. | [Probability distributions](https://chaospy.readthedocs.io/en/master/user_guide/fundamentals/probability_distributions.html) |
| [UQpy](https://uqpyproject.readthedocs.io/en/stable/) | <span class="tool-badge tool-uq">UQ library</span> | Assemble Python workflows for sampling, inference, reliability, sensitivity and surrogate models. | [Sampling](https://uqpyproject.readthedocs.io/en/stable/sampling/index.html) · [Surrogates](https://uqpyproject.readthedocs.io/en/stable/surrogates/index.html) |
| [emcee](https://emcee.readthedocs.io/en/stable/) | <span class="tool-badge tool-mcmc">MCMC sampler</span> | Sample a Bayesian posterior for parameter estimation with an affine-invariant ensemble sampler. Define the log probability and check autocorrelation and convergence before interpreting samples. | [Quickstart](https://emcee.readthedocs.io/en/stable/tutorials/quickstart/) · [Convergence and autocorrelation](https://emcee.readthedocs.io/en/stable/tutorials/autocorr/) |
| [pymoo](https://pymoo.org/) | <span class="tool-badge tool-optimization">Optimization library</span> | Solve constrained single- and multi-objective optimisation problems, including evolutionary algorithms and Pareto-front analysis. | [Getting started](https://pymoo.org/getting_started/part_1.html) · [Algorithms](https://pymoo.org/algorithms/index.html) |

Sampling-based analyses can require many solver evaluations. Estimate run counts and cost before launching a study, and check that each method matches the input assumptions and available model evaluations. Screening methods can identify less influential inputs before a more expensive analysis. Optimisation searches for good objective values; it does not by itself quantify uncertainty in those values.

## Plan and report a study

1. Define one or more outputs of interest, including units and how each is computed from solver output.
2. List uncertain inputs, their evidence-based ranges or distributions, and any dependencies.
3. Choose a method and estimate its run count. Include failed cases and solver cost in the campaign budget.
4. Run a small pilot to check that the input generator, solver interface and output extraction work across the proposed range.
5. Check convergence of estimated distributions or sensitivity measures by increasing the sample count. Review solver failures and outputs outside the model's valid domain.
6. Report assumptions, method, sample count, failed or excluded cases, convergence checks, and the output metric with uncertainty.
