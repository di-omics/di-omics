# Di Hu

**I bridge the embodiment gap in the lab.** I turn bench expertise into robotic workflows and build benchmarks to see which steps run reliably enough to scale.

<a href="https://di-omics.github.io/autonomous-lab-instruments/functional-units/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/lab-still.webp"><img src="assets/lab.webp" width="100%" alt="A simulated lab in 3D: a liquid handler, readers, an incubator, sequencers and a mobile robot around a shared bench, lit in turn for each of 5 studies"></picture></a>

<sub>1 simulated lab and 5 studies that share its instruments, from [OpenRSI](https://github.com/di-omics/autonomous-lab-instruments). [Walk through it in 3D](https://di-omics.github.io/autonomous-lab-instruments/functional-units/)</sub>

- **An automated biology lab from an empty bench in 3 weeks**, at my last company: more than 10x daily compound testing, and assay CV from about 6% to under 1%.
- **A PhD at Oxford and 4 papers**: [co-first author in *Nature Communications*](https://doi.org/10.1038/s41467-025-58137-2), and co-author of [3 more](https://github.com/di-omics/agentic-science-evals#papers) in *Developmental Cell*, *Nature Metabolism* and *Nature Communications*.
- **Winner of the past.dev challenge** at the Iterate AI Research Hackathon, November 2026, with team Butterfly Effect: forecasting GPU rental prices. [Demo](https://www.youtube.com/watch?v=oh6KsCcu3P0)

[Projects by theme](PROJECTS.md) / [Results in detail](RESULTS.md) / [The argument behind the work](THESIS.md) / [LinkedIn](https://www.linkedin.com/in/di-hu-phd-4049401a5/)

## Start here

**[plr-mcp](https://github.com/di-omics/plr-mcp)** gives any MCP client 16 tools for a liquid handler, a plate reader, a thermocycler and a heater-shaker, through PyLabRobot. It runs in simulation and has not run on an instrument yet. With [uv](https://docs.astral.sh/uv/) installed:

```bash
git clone https://github.com/di-omics/plr-mcp.git && cd plr-mcp
uv run plr-mcp-slice   # 1 transfer over MCP, then a lost reply: the run holds for a person
```

## New in December 2026

<table>
<tr>
<td width="50%" valign="top">
<a href="https://di-omics.github.io/autonomous-lab-instruments/#hall"><img src="assets/openrsi-hall.jpg" alt="OpenRSI instrument hall: 775 catalog entries drawn in 3D across 17 aisles"></a>
<p><b><a href="https://di-omics.github.io/autonomous-lab-instruments/#hall">OpenRSI instrument hall</a></b><br>Pick an instrument to see its simulated twin and what is publicly documented about its interfaces.</p>
</td>
<td width="50%" valign="top">
<a href="https://di-omics.github.io/robot-lab-handling/yam/"><img src="assets/yam-benchmark.jpg" alt="YAM benchmark: plates set down securely on 20 matched layouts, Astra 6.3 13 of 20 and Astra 6.2 4 of 20"></a>
<p><b><a href="https://di-omics.github.io/robot-lab-handling/yam/">YAM benchmark</a></b><br>2 AI models, 2 simulated robot arms and the same 20 plate layouts. Film, scores and recordings.</p>
</td>
</tr>
</table>

## 4 areas, 1 thread

I check each score the way a wet lab checks an assay: controls that separate, traps that fail, repeats that agree.

<a href="RESULTS.md"><picture><source media="(max-width: 767px)" srcset="assets/numbers-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg"><img src="assets/numbers-light.svg" width="100%" alt="Lab automation: 16 MCP tools in 1 server for 4 lab instruments (plr-mcp). Robotics: 19 lab-handling tasks for 2 robot arms in simulation (robot-lab-handling). Biology: 12 analysis decisions from a paper I co-first-authored, as tasks for AI agents (epigenomics-evals). Agentic analysis: 1,041 of 1,041 verdicts reproduced by an independent grader of 2 public benchmarks (sc-zprime)."></picture></a>

### Lab automation

From talking to an instrument to grading the agent that runs it.

- **[autonomous-lab-instruments](https://github.com/di-omics/autonomous-lab-instruments)**: the OpenRSI hall, 775 catalog entries in 3D, each with a simulated twin
- **[flex-assay-bench](https://github.com/di-omics/flex-assay-bench)**: receptor assays on an Opentrons Flex, from a digital twin to 9 dye and water runs
- **[lab-automation-evals](https://github.com/di-omics/lab-automation-evals)**: 9 simulated liquid-handling tasks for AI agents, 7 graded by what ends up in the wells
- **[star-assay-bench](https://github.com/di-omics/star-assay-bench)**: repeat the suspect well or measure a new one, on a simulated Hamilton STARlet
- **[autonomous-lab](https://github.com/di-omics/autonomous-lab)**: which of 4 stages break between a hypothesis and evidence
- **[agentic-lcms-hplc-nmr](https://github.com/di-omics/agentic-lcms-hplc-nmr)**: HPLC, LC-MS and NMR runs requested by approved method, in simulation

### Robotics

General AI models on everyday lab chores in simulation, scored by where the labware ends up.

- **[robot-lab-handling](https://github.com/di-omics/robot-lab-handling)**: 19 chores for 2 arms. Astra 6.3 set 13 of 20 plates down securely, 6.2 set 4
- **[robot-lab-judge](https://github.com/di-omics/robot-lab-judge)**: can a vision model tell from pictures alone whether the chore passed?
- **[lab-in-the-loop](https://github.com/di-omics/lab-in-the-loop)**: the progress report, with every recording of the plate comparison

### Biology

What a scientist knows, written down so an agent or a reward can be graded against it.

- **[epigenomics-evals](https://github.com/di-omics/epigenomics-evals)** and **[agentic-science-evals](https://github.com/di-omics/agentic-science-evals)**: 24 analysis decisions from 4 papers I co-authored
- **[drugdev-gym](https://github.com/di-omics/drugdev-gym)**: 10 simulated drug-development environments, each reward checked against planted mistakes
- **[longevity-rl](https://github.com/di-omics/longevity-rl)**: batch selection and 8 aging clocks, all simulated, scored against a hidden truth
- **[cellgemma-knockdown-check](https://github.com/di-omics/cellgemma-knockdown-check)**: an open cell model did not beat simple averages on 20 knockdowns

### Agentic analysis

The benchmarks that grade AI agents, checked like assays.

- **[sc-zprime](https://github.com/di-omics/sc-zprime)**: an independent grader that agrees with all 1,041 published verdicts of 2 benchmarks
- **[sc-controls](https://github.com/di-omics/sc-controls)**: the right and wrong methods 1 scBench task names, run as code: a wrong one can pass
- **[retest-or-explore](https://github.com/di-omics/retest-or-explore)**: repeat a reading or test a new drug? A coding agent's rule still edges out a small RL policy

[More projects, by theme](PROJECTS.md)

## What ran where

**On real instruments:** [11 operations](https://github.com/di-omics/autonomous-lab/tree/main/evidence) passed with a person watching, none with liquid (1 plate read failed); the whole-genome deck choreography, end to end, on an [Opentrons Flex](https://github.com/di-omics/ot-flex-automation); 9 dye and water runs on a Flex, 6 finished ([sim to real](https://di-omics.github.io/flex-assay-bench/sim-to-real/)); and tip pickup measured on an [OT-One](https://github.com/di-omics/opentrons-drivers).

**On real public data:** the 24 paper decisions, the regraded benchmarks, the sc-controls run, the CellGemma check and the drug-screen replay.

**In simulation only:** the other repositories, unless a README says otherwise. No repository here claims a wet end-to-end biological result yet. [The full record](RESULTS.md#what-ran-where)
