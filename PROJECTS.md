# Projects by theme

[Profile](https://github.com/di-omics) / [Results in detail](RESULTS.md) / [The argument behind the work](THESIS.md)

1 line per project, with the areas in the order of the profile. Findings and their limits are in [Results in detail](RESULTS.md) and in each project's README.

| Area | Sections |
| :--- | :--- |
| **[Lab automation](#lab-automation)** | [Instrument interfaces](#instrument-interfaces) / [Autonomous labs](#autonomous-labs) / [Assay benches and agent evals](#assay-benches-and-agent-evals) |
| **[Robotics](#robotics)** | [Robot benchmarks and studies](#robot-benchmarks-and-studies) / [Simulation, vision and tools](#simulation-vision-and-tools) |
| **[Biology](#biology)** | [Decisions from published papers](#decisions-from-published-papers) / [Reward and model checks](#reward-and-model-checks) / [Omics workflows](#omics-workflows) |
| **[Agentic analysis](#agentic-analysis)** | [Benchmark checks](#benchmark-checks) / [Experiment choice](#experiment-choice) |
| **[More](#more)** | [ML foundations](#ml-foundations) / [Hackathons](#hackathons) / [Plans and early drafts](#plans-and-early-drafts) |

<a name="instruments-and-omics"></a>

## Lab automation

### Instrument interfaces

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/plr-mcp"><b>plr-mcp</b></a><br><a href="https://github.com/di-omics/plr-mcp/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/plr-mcp/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">16 MCP tools on PyLabRobot, 11 of which set up, drive or read 4 kinds of instrument. It has run only in simulation so far.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/autonomous-lab-instruments"><b>autonomous-lab-instruments</b></a><br><a href="https://github.com/di-omics/autonomous-lab-instruments/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/autonomous-lab-instruments/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">The OpenRSI hall: 775 catalog entries in 3D, each with a simulated twin from 1 of 52 simulation classes. 286 have a device route documented in a cited source, not a tested connection. <a href="https://di-omics.github.io/autonomous-lab-instruments/#hall">Hall</a> / <a href="https://di-omics.github.io/autonomous-lab-instruments/functional-units/">Workcells</a></td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/agentic-lcms-hplc-nmr"><b>agentic-lcms-hplc-nmr</b></a><br><a href="https://github.com/di-omics/agentic-lcms-hplc-nmr/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/agentic-lcms-hplc-nmr/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">5 MCP tools that request HPLC, LC-MS and NMR runs by approved method, in simulation. <a href="https://di-omics.github.io/agentic-lcms-hplc-nmr/demo/">View the run</a></td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/opentrons-drivers"><b>opentrons-drivers</b></a><br><a href="https://github.com/di-omics/opentrons-drivers/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/opentrons-drivers/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">Opentrons control drivers with a built-in simulator. Only the OT-One path has a recorded hardware run: a tip pickup, with no liquid handling.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/plr-reverse-engineer"><b>plr-reverse-engineer</b></a><br><a href="https://github.com/di-omics/plr-reverse-engineer/actions/workflows/tests.yml"><img alt="tests" src="https://github.com/di-omics/plr-reverse-engineer/actions/workflows/tests.yml/badge.svg"></a></td>
<td width="66%">Playbooks for 5 instruments that have no published automation API. None of their command sets is decoded yet.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/pylabrobot/tree/facsmelody-sorter"><b>pylabrobot, my fork</b></a></td>
<td width="66%">A FACSMelody cell-sorter backend on a branch of my <a href="https://github.com/PyLabRobot/pylabrobot">PyLabRobot</a> fork, tested without hardware. The sorter's command set is not decoded yet: 0 of 9 commands.</td></tr>
</table>

### Autonomous labs

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/autonomous-lab"><b>autonomous-lab</b></a><br><a href="https://github.com/di-omics/autonomous-lab/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/autonomous-lab/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">Computes which of 4 stages break between a hypothesis and evidence: execute, measure, decide or record.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/agentic-lab-guide"><b>agentic-lab-guide</b></a><br><a href="https://github.com/di-omics/agentic-lab-guide/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/agentic-lab-guide/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">A draft step-by-step guide to agent-driven instruments, tested in simulation only, starting with the Hamilton STAR. <a href="https://di-omics.github.io/agentic-lab-guide/">Read it</a></td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/plr-lab-world"><b>plr-lab-world</b></a><br><a href="https://github.com/di-omics/plr-lab-world/actions/workflows/tests.yml"><img alt="tests" src="https://github.com/di-omics/plr-lab-world/actions/workflows/tests.yml/badge.svg"></a></td>
<td width="66%">9 instrument stations and a small cell-assay loop with a dye check, all simulated. <a href="https://di-omics.github.io/plr-lab-world/replay.html">Stations</a> / <a href="https://di-omics.github.io/plr-lab-world/loop.html">Loop</a></td></tr>
</table>

### Assay benches and agent evals

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/flex-assay-bench"><b>flex-assay-bench</b></a><br><a href="https://github.com/di-omics/flex-assay-bench/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/flex-assay-bench/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">Receptor assays on an Opentrons Flex: 10 simulated protocols, a digital twin, and 9 dye and water runs of 4 other protocols on a real Flex, 6 finished and no plate read. <a href="https://di-omics.github.io/flex-assay-bench/twin/">Twin</a> / <a href="https://di-omics.github.io/flex-assay-bench/sim-to-real/">Real runs</a></td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/star-assay-bench"><b>star-assay-bench</b></a><br><a href="https://github.com/di-omics/star-assay-bench/actions/workflows/tests.yml"><img alt="tests" src="https://github.com/di-omics/star-assay-bench/actions/workflows/tests.yml/badge.svg"></a></td>
<td width="66%">A simulated Hamilton STARlet bench for 1 judgment call: after a suspect well, repeat it or measure something new.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/lab-automation-evals"><b>lab-automation-evals</b></a><br><a href="https://github.com/di-omics/lab-automation-evals/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/lab-automation-evals/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">9 simulated liquid-handling tasks for AI agents with 100 scripted controls. 7 of the tasks are graded by what ends up in the wells. No person has reviewed the tasks or their answer keys yet.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/benchmarks"><b>benchmarks</b></a></td>
<td width="66%">Evaluation notes for 6 projects, as of July 2026. Parts of them are out of date. Each project's own README is the current record.</td></tr>
</table>

<a name="robotics-and-vision"></a>

## Robotics

### Robot benchmarks and studies

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/robot-lab-handling"><b>robot-lab-handling</b></a></td>
<td width="66%">19 graded lab tasks for 2 simulated robot arms, scored by where the labware ends up. <a href="https://di-omics.github.io/robot-lab-handling/yam/">YAM benchmark</a></td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/robot-lab-judge"><b>robot-lab-judge</b></a><br><a href="https://github.com/di-omics/robot-lab-judge/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/robot-lab-judge/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">Can a vision model tell from camera pictures alone whether a simulated robot's task passed? The test split is still sealed.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/lab-in-the-loop"><b>lab-in-the-loop</b></a></td>
<td width="66%">A progress report on the simulated robot handoffs, the real Flex dye and water runs and the OpenRSI simulations. <a href="https://di-omics.github.io/lab-in-the-loop/">Read it</a></td></tr>
</table>

### Simulation, vision and tools

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/plr-lab-robot"><b>plr-lab-robot</b></a><br><a href="https://github.com/di-omics/plr-lab-robot/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/plr-lab-robot/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">Simulation only: a PyLabRobot arm simulator with a modeled wrist camera and gated uncap and recap skills.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/lab-cv"><b>lab-cv</b></a><br><a href="https://github.com/di-omics/lab-cv/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/lab-cv/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">Bench and time-lapse vision demos on synthetic images, scored blind against planted ground truth.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/awesome-wetlab-cv"><b>awesome-wetlab-cv</b></a><br><a href="https://github.com/di-omics/awesome-wetlab-cv/actions/workflows/check.yml"><img alt="check" src="https://github.com/di-omics/awesome-wetlab-cv/actions/workflows/check.yml/badge.svg"></a></td>
<td width="66%">A reading and tools list for lab computer vision, microscopy and cell tracking.</td></tr>
</table>

<a name="scientific-benchmarks"></a>

## Biology

### Decisions from published papers

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/epigenomics-evals"><b>epigenomics-evals</b></a><br><a href="https://github.com/di-omics/epigenomics-evals/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/epigenomics-evals/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">12 analysis decisions from a paper I co-first-authored, as agent tasks with controls for each grader. AI models drafted the tasks, and their answer keys still need a person's review.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/agentic-science-evals"><b>agentic-science-evals</b></a><br><a href="https://github.com/di-omics/agentic-science-evals/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/agentic-science-evals/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">12 more, from 3 papers I co-authored, with 1 run per task by each of 3 models. AI models drafted these too, and their answer keys still need a person's review.</td></tr>
</table>

### Reward and model checks

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/drugdev-gym"><b>drugdev-gym</b></a><br><a href="https://github.com/di-omics/drugdev-gym/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/drugdev-gym/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">10 simulated drug-development environments. A card shows which bench mistakes each reward can see.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/longevity-rl"><b>longevity-rl</b></a><br><a href="https://github.com/di-omics/longevity-rl/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/longevity-rl/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">2 simulated benchmarks: choosing batches on a fixed assay budget, and reading 8 aging clocks against a hidden truth.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/cellgemma-knockdown-check"><b>cellgemma-knockdown-check</b></a></td>
<td width="66%">A small test of an 8-bit copy of Google's open CellGemma model on 20 K562 gene knockdowns. In this test it did not beat simple averages.</td></tr>
</table>

### Omics workflows

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/ot-flex-automation"><b>ot-flex-automation</b></a><br><a href="https://github.com/di-omics/ot-flex-automation/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/ot-flex-automation/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">Deck movements and operator handoffs for sequencing on the Opentrons Flex. The whole-genome and methylation files are water-only.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/fullstack-omics"><b>fullstack-omics</b></a><br><a href="https://github.com/di-omics/fullstack-omics/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/fullstack-omics/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">Simulated single-cell RNA and whole-genome sequencing workflows, from planning to analysis handoff.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/omics-demos"><b>omics-demos</b></a><br><a href="https://github.com/di-omics/omics-demos/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/omics-demos/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">Synthetic sequencing data with known answers, for checking omics analyses. <a href="https://di-omics.github.io/omics-demos/">Browse the demos</a></td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/plr-minimum-effective"><b>plr-minimum-effective</b></a><br><a href="https://github.com/di-omics/plr-minimum-effective/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/plr-minimum-effective/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">A simulated search for the most unique sequencing reads per dollar, scored against a known optimum.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/spatial-flow"><b>spatial-flow</b></a><br><a href="https://github.com/di-omics/spatial-flow/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/spatial-flow/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">A synthetic spatial-biology lab demo: specimen identity, image review and batch balance.</td></tr>
</table>

## Agentic analysis

### Benchmark checks

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/sc-zprime"><b>sc-zprime</b></a><br><a href="https://github.com/di-omics/sc-zprime/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/sc-zprime/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">An independent grader that reproduces all 1,041 published scBench and SpatialBench verdicts.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/sc-controls"><b>sc-controls</b></a><br><a href="https://github.com/di-omics/sc-controls/actions/workflows/check.yml"><img alt="check" src="https://github.com/di-omics/sc-controls/actions/workflows/check.yml/badge.svg"></a></td>
<td width="66%">Scripted positive and negative controls for 1 scBench task, run on its public data and graded with its own window.</td></tr>
</table>

### Experiment choice

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/retest-or-explore"><b>retest-or-explore</b></a></td>
<td width="66%">Repeat a surprising reading or test something new? Written rules against trained policies, on a public drug screen.</td></tr>
</table>

## More

### ML foundations

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/ml-design-loops"><b>ml-design-loops</b></a></td>
<td width="66%">3 simulated design and assay-optimization loops, 1 with a gate that accepts, rejects or escalates its predictions.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/ml-foundations"><b>ml-foundations</b></a></td>
<td width="66%">A PyTorch lab notebook for controlled FashionMNIST experiments. Only the baseline has run.</td></tr>
</table>

### Hackathons

<table>
<tr><td width="34%"><a href="https://www.youtube.com/watch?v=oh6KsCcu3P0"><b>Butterfly Effect, team project</b></a></td>
<td width="66%">Won the past.dev challenge at the Iterate AI Research Hackathon, November 2026, for forecasting GPU rental prices. I contributed the critic that decided which changes to keep.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/bay-hack"><b>bay-hack</b></a><br><a href="https://github.com/di-omics/bay-hack/actions/workflows/ci.yml"><img alt="ci" src="https://github.com/di-omics/bay-hack/actions/workflows/ci.yml/badge.svg"></a></td>
<td width="66%">TubeProof checks that a tube is open before it allows the next liquid-handling step. The demo is simulated and its camera check is modeled. <a href="https://di-omics.github.io/bay-hack/">Try it</a></td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/someplace"><b>someplace</b></a></td>
<td width="66%">A concept page for a voice companion inside a generated world, written for Hack with VoiceOS in August 2026.</td></tr>
</table>

### Plans and early drafts

Written down, with little or nothing run yet.

<table>
<tr><td width="34%"><a href="https://github.com/di-omics/robot-policy-evals"><b>robot-policy-evals</b></a></td>
<td width="66%">A study plan: how much does choosing and reporting a checkpoint on the same episodes inflate its score?</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/liquid-policy-robustness"><b>liquid-policy-robustness</b></a></td>
<td width="66%">Liquid neural networks against MLPs and LSTMs on a simulated robot arm. The noise sweep is pending.</td></tr>
<tr><td width="34%"><a href="https://github.com/di-omics/robotics-devkit"><b>robotics-devkit</b></a></td>
<td width="66%">A project template with prompt and config files for moving robot code from simulation to hardware. It holds no example run.</td></tr>
</table>
