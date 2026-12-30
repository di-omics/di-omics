# Di Hu

### Scaling RL with an autonomous lab in the loop, toward biological superintelligence.

So far, in these repositories, that loop runs only in simulation and on replayed public data: no real instrument is in it, and there is no wet biological result here yet. [What ran where](#what-ran-where)

**I bridge the [embodiment gap](THESIS.md#the-short-version) between scientific expertise and robotic execution.** I turn bench expertise into robotic workflows and build benchmarks to see which steps run reliably enough to scale.

- **An automated biology lab from an empty bench in 3 weeks**, at my last company: more than 10x daily compound testing, and assay variability (CV) from about 6% to under 1%. Its code and data stay there, so none of it is in these repositories.
- **Reinforcement learning (RL) on a replayed public drug screen**, standing in for the lab in the loop: a 256-parameter policy picks what goes in each well, a new drug or a first repeat. After 16,384 training episodes it beat its untrained start and both simple rules, but not the rule a coding agent wrote. [The curve](#scaling-rl-so-far)
- **On real instruments, in these repositories**: 9 dye and water runs on an Opentrons Flex, a pipetting robot, each [shown in 3D beside its simulation](https://di-omics.github.io/flex-assay-bench/sim-to-real/), with 6 finished and no plate read; 11 supervised operations on 4 instruments with no liquid; and the deck movements of a sequencing prep. [What ran where](#what-ran-where)
- **A PhD at Oxford and 4 papers**: [co-first author in *Nature Communications*](https://doi.org/10.1038/s41467-025-58137-2), benchmarking the epigenomics method CUT&Tag against ENCODE ChIP-seq, and co-author of 3 more in [*Developmental Cell*](https://doi.org/10.1016/j.devcel.2024.05.014), [*Nature Metabolism*](https://doi.org/10.1038/s42255-021-00422-7) and [*Nature Communications*](https://doi.org/10.1038/s41467-025-60099-4).
- **Winner of the past.dev challenge** at the Iterate AI Research Hackathon, November 2026, with team Butterfly Effect: forecasting GPU rental prices. I contributed the critic that decided which changes to keep. [Demo](https://www.youtube.com/watch?v=oh6KsCcu3P0)

[Demos in a browser](#see-it-nothing-to-install) / [Projects by theme](PROJECTS.md) / [Results in detail](RESULTS.md) / [The argument behind the work](THESIS.md) / [LinkedIn](https://www.linkedin.com/in/di-hu-phd-4049401a5/)

## Scaling RL, so far

Does RL with a lab in the loop choose experiments better as it trains longer? The choice here: when a reading is surprising, repeat it or test something new?

<a href="https://github.com/di-omics/retest-or-explore#scaling-rl"><picture><source media="(max-width: 1011px)" srcset="assets/scaling-rl-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/scaling-rl-dark.svg"><img src="assets/scaling-rl-light.svg" width="100%" alt="Learning curve of the scaling run in retest-or-explore, a replay of a public drug screen with no new experiment: score after 384 wells, the share of squared prediction error that screening removes, on 80 test cell lines, against training episodes. Higher is better. Mean of 4 seeds: 0.281 untrained, 0.257 after 64 episodes, 0.271 after 256, 0.291 after 1,024, 0.299 after 4,096 and 0.305 after 16,384. Scripted planners on the same campaigns: never retest 0.282, the fixed repeat rule 0.293 and a coding agent's rule 0.313. Dots show the 4 seeds, which spread from 0.203 to 0.294 at 64 episodes and from 0.301 to 0.309 at 16,384"></picture></a>

The lab here is a replay of the public PRISM drug screen, read on 3 replicate plates: every repeat and every new test returns a reading that really happened, and no new experiment ran. A 256-parameter policy was trained from scratch by REINFORCE, with 4 seeds, and scored on 80 cell lines it was never trained on; the test lines and the analysis plan were frozen before any training. 1 episode is 1 play of a 384-well campaign. The score is the share of squared prediction error that screening removes: 0 means no better than not screening.

- **More training kept helping, by smaller steps.** From 1,024 episodes on, the mean score rose at each 4x step, to 0.305 at 16,384 episodes. The last step, a later checkpoint of the same 4 runs, added 0.0060 (95% interval 0.0005 to 0.0134). At 64 and 256 episodes the mean was below the untrained start, within the noise.
- **It beat both simple rules, but not the rule a coding agent wrote.** At 16,384 episodes, on the same 80 test cell lines, the paired 95% interval of each of these 3 gaps excludes 0.
- **Limits.** 1 dataset, 1 small network and 1 set of training settings. Every score here uses the prediction step of the agent's rule, so only the choice of wells differs: the policy was trained through that step, and the 2 simple rules were not built for it. A higher score does not show that the policy learned when to retest.

[Scaling RL](https://github.com/di-omics/retest-or-explore#scaling-rl) / [Where RL loses](https://github.com/di-omics/retest-or-explore#where-rl-loses)

In simulation only: [star-assay-bench](https://github.com/di-omics/star-assay-bench) asks the same question on a Hamilton STARlet with transfer errors, where a learned next-well policy (a contextual bandit) levels off after about 2,000 training cases. [drugdev-gym](https://github.com/di-omics/drugdev-gym) checks its rewards against planted mistakes before anything is trained on them at scale: so far they reliably reject 30 of 62.

## See it, nothing to install

<a href="https://di-omics.github.io/autonomous-lab-instruments/functional-units/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/lab-still.webp"><img src="assets/lab.webp" width="100%" alt="A simulated lab in 3D: a liquid handler, readers, an incubator, sequencers and a mobile robot around a shared bench, lit in turn for each of 5 proposed workcells"></picture></a>

A 3D simulation, not a photo of a real lab and not where the RL runs: 5 proposed workcells that use 13 instruments of the [OpenRSI instrument hall](https://di-omics.github.io/autonomous-lab-instruments/#hall). [Walk through it in 3D](https://di-omics.github.io/autonomous-lab-instruments/functional-units/)

<p align="center">
<a href="https://di-omics.github.io/flex-assay-bench/sim-to-real/"><img src="assets/flex-real-run.jpg" width="410" alt="A real Opentrons Flex seen by its own deck camera, with tip racks and plates on the deck. 9 dye and water runs of 4 protocols: 6 finished, 0 plates read, no volume measured yet"></a>
<a href="https://di-omics.github.io/autonomous-lab-instruments/#hall"><img src="assets/openrsi-hall.jpg" width="410" alt="OpenRSI instrument hall card: 775 catalog entries in 17 aisles, drawn in 3D. 286 have a device route on paper, not a tested connection. Picture: part of the hall drawing"></a>
<a href="https://di-omics.github.io/robot-lab-handling/yam/"><img src="assets/yam-benchmark.jpg" width="410" alt="YAM benchmark card, MuJoCo simulation: each of 2 AI models is given both arms. Plates placed on the same 20 layouts, 1 attempt each: Astra 6.3 13 of 20, Astra 6.2 6 of 20, exact paired sign test p = 0.065. Picture: the last frame of 1 of the 40 scored recordings, Astra 6.3 on layout 1, with the plate set on the black tray"></a>
<a href="https://di-omics.github.io/plr-lab-world/loop.html"><img src="assets/loop-dye-check.jpg" width="410" alt="In vitro lab in the loop card: in simulation, with 1 pipetting channel 40% low, runs that misjudge a compound family: 100 of 100 with plate controls only, 6 of 100 with a dye check. Chart: the error of the loop's statistical model for the family on that channel, averaged over 100 runs, stays at -0.18 pEC50 over 3 rounds with plate controls only and at 0.00 with the dye check. Bands are 3 of the model's own standard deviations"></a>
</p>

- **[A real Flex run beside its twin](https://di-omics.github.io/flex-assay-bench/sim-to-real/)**: each of the 9 dye and water runs is shown in 3D next to its simulation, 5 of them with film. No volume was measured and no plate was read.
- **[OpenRSI instrument hall](https://di-omics.github.io/autonomous-lab-instruments/#hall)**: pick 1 of the 775 catalog entries to see which software interfaces are documented for it and where the evidence ends. 286 have a device route on paper, not a tested connection.
- **[2 AI models on 2 simulated arms](https://di-omics.github.io/robot-lab-handling/yam/)** (the YAM benchmark): Astra 6.3 and 6.2, both language models, are each given 2 simulated YAM robot arms and the same 20 plate layouts, 1 attempt each: 13 plates placed against 6 (exact paired sign test, p = 0.065), or 13 against 4 when the tray floor must also carry the plate. Neither passed any of 18 exploratory handoff and dexterity trials unaided.
- **[Simulated in vitro lab in the loop](https://di-omics.github.io/plr-lab-world/loop.html)**: a fixed script with a small statistical model, with no RL and no language model, runs a simulated cell lab. 1 pipetting channel serves every compound of 1 family. When a planted fault makes it deliver 40% too little, the plate's usual quality checks still pass, and the loop misjudges a compound family in 100 of 100 runs. With a dye check, 6 of 100, about as often as when nothing is wrong.

Also in a browser: [a simulated HPLC, LC-MS and NMR round](https://di-omics.github.io/agentic-lcms-hplc-nmr/demo/) / [a draft guide to putting an agent on an instrument, tested in simulation only](https://di-omics.github.io/agentic-lab-guide/)

## Run it in 2 lines

**[plr-mcp](https://github.com/di-omics/plr-mcp)** gives an AI agent 16 tools, 11 of which set up, drive or read a liquid handler, a plate reader, a thermocycler and a heater-shaker. It uses MCP, the standard way AI agents call tools, on top of PyLabRobot, an open-source library for lab robots. It runs in simulation, where 2 demos call it with plain code over MCP. No instrument run and no AI agent run is reported yet. With [uv](https://docs.astral.sh/uv/) installed, these 2 lines run 1 simulated transfer over MCP, then the same transfer again with the reply lost on purpose: the run waits for a person.

```bash
git clone https://github.com/di-omics/plr-mcp.git && cd plr-mcp
uv run plr-mcp-slice
```

## What ran where

**On real instruments:**

- 9 dye and water runs of 4 protocols on an Opentrons Flex, with no cells or assay reagents: 6 finished, 3 stopped early, and no plate went to a reader ([sim to real](https://di-omics.github.io/flex-assay-bench/sim-to-real/)).
- [11 operations](https://github.com/di-omics/autonomous-lab/blob/main/evidence/README.md#counts-in-the-current-file) passed with a person watching in July 2026, by my own record (the run cards are private). They ran from PyLabRobot scripts, not through plr-mcp, and none used liquid: 4 on a liquid handler, 1 plate handoff onto a heater-shaker, 3 on a thermocycler and 3 on a plate reader (a USB probe, bring-up and a tray cycle). A 12th, an absorbance read on that plate reader, failed, and the reader has not returned a reading yet.
- The deck movements of a whole-genome sequencing prep ran end to end on an [Opentrons Flex](https://github.com/di-omics/ot-flex-automation); its public files are water only.
- On an [OT-One](https://github.com/di-omics/opentrons-drivers), the pipette picked up a tip and kept it through a lift, with no liquid.

**On real public data:** [24 analysis decisions from 4 papers](RESULTS.md#biology), written as tasks; [2 public agent benchmarks](https://github.com/di-omics/sc-zprime), regraded; [1 of their tasks](https://github.com/di-omics/sc-controls), with its right and wrong methods run as code; [an open cell model](https://github.com/di-omics/cellgemma-knockdown-check), tested on 20 gene knockdowns; and [a public drug screen](https://github.com/di-omics/retest-or-explore), replayed, with its RL runs trained and scored on it.

**In simulation only:** every other instrument, robot and assay result in these repositories. 1 simulated plate reader in the instrument hall takes its readout from 1 [real reader record](https://github.com/di-omics/autonomous-lab-instruments/blob/main/instrument-twins/scorecard/bmg_clariostar_fidelity.md) and is also compared with a second, both published by a third party. That is not a hardware validation. [The full record](RESULTS.md#what-ran-where)

## 4 areas, 1 thread

My bet: the instruments already on lab benches are enough, and the missing layer is a scientist's judgment written down so that a machine can act on it and be checked against it. So I check a score the way a wet lab checks an assay: controls that must separate, traps (planted wrong answers) that must fail, and repeats that must agree. Many of the model results here are still 1 run each, so the repeats are the open part. [The argument](THESIS.md)

<a href="RESULTS.md"><picture><source media="(max-width: 767px)" srcset="assets/numbers-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg"><img src="assets/numbers-light.svg" width="100%" alt="Lab automation: 286 of 775 catalog entries in the OpenRSI instrument hall have a device route documented in a cited source, on paper and not a tested connection (autonomous-lab-instruments). Robotics: 13 against 6 of 20 plates placed by 2 AI models on simulated robot arms, 1 attempt per layout, exact paired sign test p = 0.065 (robot-lab-handling). Biology: 12 analysis decisions from a paper I co-first-authored, as tasks for AI agents, drafted by AI models with answer keys not yet reviewed by a person (epigenomics-evals). Agentic analysis: in 33 of 91 cases, the 3 published runs of the same agent on the same task disagreed, on the 6 public example tasks of the benchmark scBench (sc-zprime)."></picture></a>

### Lab automation

From talking to an instrument to grading the agent that runs it.

- **[autonomous-lab-instruments](https://github.com/di-omics/autonomous-lab-instruments)**: the OpenRSI hall: 775 entries in 3D, 286 with a device route on paper, untested
- **[flex-assay-bench](https://github.com/di-omics/flex-assay-bench)**: 10 simulated Flex protocols, and 9 dye and water runs of 4 other protocols on a real Flex
- **[plr-lab-world](https://github.com/di-omics/plr-lab-world)**: simulated cell lab: a silent pipetting fault misleads 100 of 100 runs, 6 of 100 with a dye check
- **[lab-automation-evals](https://github.com/di-omics/lab-automation-evals)**: 9 simulated liquid-handling tasks for AI agents, 7 graded by what ends up in the wells
- **[star-assay-bench](https://github.com/di-omics/star-assay-bench)**: repeat the suspect well or measure a new one, on a simulated Hamilton STARlet
- **[autonomous-lab](https://github.com/di-omics/autonomous-lab)**: computes how far a real protocol runs unattended today (to step 1 of 18) and what stops it
- **[agentic-lcms-hplc-nmr](https://github.com/di-omics/agentic-lcms-hplc-nmr)**: a script requests HPLC, LC-MS and NMR runs by approved method, in simulation

### Robotics

General AI models on everyday lab handling in simulation, scored by where the labware ends up.

- **[robot-lab-handling](https://github.com/di-omics/robot-lab-handling)**: 19 lab tasks for 2 simulated arms, and the plate comparison above
- **[robot-lab-judge](https://github.com/di-omics/robot-lab-judge)**: from pictures alone, did a task pass? A small open-weight model, zero-shot: about a coin flip
- **[lab-in-the-loop](https://github.com/di-omics/lab-in-the-loop)**: a robotics progress report: every recording of that plate comparison and its [40-row trial table](https://github.com/di-omics/lab-in-the-loop/blob/main/astra-dec13.csv)

### Biology

Analysis decisions from papers I co-authored, written as tasks an agent can be graded on, and bench rules written as rewards. AI models drafted the paper tasks, and their answer keys still need a person's review. In drugdev-gym, 52 of the 53 bench rules are still drafts. The 1 expert verdict so far removed a rule, so none is confirmed by an expert yet.

- **[epigenomics-evals](https://github.com/di-omics/epigenomics-evals)** and **[agentic-science-evals](https://github.com/di-omics/agentic-science-evals)**: 12 analysis decisions each, from 4 papers I co-authored
- **[drugdev-gym](https://github.com/di-omics/drugdev-gym)**: 10 simulated drug-development environments; the reward reliably rejects 30 of 62 traps
- **[longevity-rl](https://github.com/di-omics/longevity-rl)**: batch selection and 8 aging clocks, all simulated, scored against a hidden truth
- **[cellgemma-knockdown-check](https://github.com/di-omics/cellgemma-knockdown-check)**: an open cell model did not beat simple averages on 20 gene knockdowns

### Agentic analysis

The benchmarks that grade AI agents, checked like assays.

- **[sc-zprime](https://github.com/di-omics/sc-zprime)**: 2 benchmarks regraded. On 6 scBench tasks, 3 repeats disagreed in 33 of 91 task and setup pairs
- **[sc-controls](https://github.com/di-omics/sc-controls)**: 1 scBench task's right and wrong methods, run as code: a wrong one can pass
- **[retest-or-explore](https://github.com/di-omics/retest-or-explore)**: retest or try a new drug? A coding agent's rule edges out a small RL policy ([the curve](#scaling-rl-so-far))

[More projects, by theme](PROJECTS.md)
