# Projects by theme

[Profile](https://github.com/di-omics) / [The argument behind the work](THESIS.md)

Projects grouped by the 4 areas of the [profile](https://github.com/di-omics), then 2 more sections: reinforcement learning and ML, and hackathons. The profile shows drugdev-gym and longevity-rl under Biology.

| Area | Sections |
| --- | --- |
| [Biology](#biology) | [Decisions from published papers](#decisions-from-published-papers) / [Model checks](#model-checks) / [Omics workflows](#omics-workflows) |
| [Agentic analysis](#agentic-analysis) | [Benchmark checks](#benchmark-checks) / [Experiment choice](#experiment-choice) |
| [Lab automation](#lab-automation) | [Instrument interfaces](#instrument-interfaces) / [Autonomous labs](#autonomous-labs) / [Evals and evaluation notes](#evals-and-evaluation-notes) |
| [Robotics](#robotics) | [Robot benchmarks and studies](#robot-benchmarks-and-studies) / [Simulation, vision and tools](#simulation-vision-and-tools) |
| Also | [Reinforcement learning and ML](#reinforcement-learning-and-ml) / [Hackathons](#hackathons) |

<a name="scientific-benchmarks"></a>

## Biology

### Decisions from published papers

| Project | What you can inspect |
| --- | --- |
| [epigenomics-evals](https://github.com/di-omics/epigenomics-evals) | 12 analysis decisions from a published epigenomics paper, written as agent tasks with controls for each grader. |
| [agentic-science-evals](https://github.com/di-omics/agentic-science-evals) | 12 analysis decisions from 3 more published papers, written as agent tasks with controls for each grader, with the results of 1 run per task by each of 3 Claude models. |

### Model checks

| Project | What you can inspect |
| --- | --- |
| [cellgemma-knockdown-check](https://github.com/di-omics/cellgemma-knockdown-check) | A test, planned and committed before the run, of Google's open CellGemma model on 20 K562 gene knockdowns from the Virtual Cell Challenge's held-out lists, scored against real Perturb-seq data. It did not beat simple averages. |

### Omics workflows

| Project | What you can inspect |
| --- | --- |
| [ot-flex-automation](https://github.com/di-omics/ot-flex-automation) | Deck movements and operator handoffs for sequencing on the Opentrons Flex. The public whole-genome and methylation profiles use water for motion tests. |
| [fullstack-omics](https://github.com/di-omics/fullstack-omics) | Simulated single-cell RNA and whole-genome sequencing workflows from planning to analysis handoff. |
| [omics-demos](https://github.com/di-omics/omics-demos) | Synthetic sequencing data with known answers for checking omics analyses. [Browse the demos](https://di-omics.github.io/omics-demos/). |
| [plr-minimum-effective](https://github.com/di-omics/plr-minimum-effective) | A simulated study of unique sequencing reads per dollar, scored against a known optimum. |
| [spatial-flow](https://github.com/di-omics/spatial-flow) | A synthetic spatial-biology lab demo for following specimen identity, reviewing images, and balancing batches. |

## Agentic analysis

### Benchmark checks

| Project | What you can inspect |
| --- | --- |
| [sc-zprime](https://github.com/di-omics/sc-zprime) | An independent grader reproduces published scBench and SpatialBench verdicts. Tracing the methods behind the answers shows where shortcuts earn credit. |
| [sc-controls](https://github.com/di-omics/sc-controls) | Scripted positive and negative controls run on the public data for 1 scBench task and are graded against its published pass window. |

### Experiment choice

| Project | What you can inspect |
| --- | --- |
| [retest-or-explore](https://github.com/di-omics/retest-or-explore) | A replay benchmark for 1 choice in a screen: repeat a surprising reading or test something new. It replays the drug and cell line pairs of a public drug screen that were read on all 3 replicate plates, and scores each rule on 20 cell lines the coding agent never saw. v0: 1 agent run. An RL pilot then scores a small trained policy on 60 more held-out lines, where the agent's revised rule still scores higher. A scaling run retrains that policy design from scratch up to 16,384 episodes and scores it on 80 lines never used for testing before: still rising, and still below the agent's rule. A replay on the same 80 lines, designed after seeing those results, hands each of a campaign's 4 successive plates of 96 wells to the scaling run's 4 policies at 16,384 episodes or to the agent's rule: the wells chosen on the last 2 plates account for most of the policies' final gap, even though the policies are furthest behind after plate 1. |

<a name="instruments-and-omics"></a>

## Lab automation

### Instrument interfaces

| Project | What you can inspect |
| --- | --- |
| [autonomous-lab-instruments](https://github.com/di-omics/autonomous-lab-instruments) | The OpenRSI instrument hall: 775 catalog entries in 3D, each with a simulated twin and what is publicly documented about its software interfaces. [Open the hall](https://di-omics.github.io/autonomous-lab-instruments/#hall). It also holds [5 simulated workcells](https://di-omics.github.io/autonomous-lab-instruments/functional-units/): 1 lab and 5 studies that share its instruments. Simulation only. |
| [plr-mcp](https://github.com/di-omics/plr-mcp) | 16 MCP tools for 4 instrument types, on PyLabRobot. Simulation by default; on a real liquid handler nothing moves until a tool call passes `home=true` or `confirm=true`. With a run record on, a call retried under the same action ID runs at most once. |
| [agentic-lcms-hplc-nmr](https://github.com/di-omics/agentic-lcms-hplc-nmr) | The server exposes 5 MCP tools. The agent requests measurements by naming an approved method. A simulated HPLC, LC-MS and NMR run shows how the system handles lost replies and records operator decisions. [Simulated run](https://di-omics.github.io/agentic-lcms-hplc-nmr/demo/). |
| [opentrons-drivers](https://github.com/di-omics/opentrons-drivers) | A control driver for Opentrons robots with a built-in simulator, plus tip-pickup calibration findings from a bench OT-One. Only the OT-One serial path has a recorded hardware run; the OT-2 and Flex path connects and identifies the robot but does not move it through the driver yet. |
| [pylabrobot (fork)](https://github.com/di-omics/pylabrobot/tree/facsmelody-sorter) | The FACSMelody cell-sorter backend lives on the linked branch of my fork of the [upstream PyLabRobot SDK](https://github.com/PyLabRobot/pylabrobot). It is tested without hardware, in dry-run and chatterbox modes, and has not yet been run against an instrument. |
| [plr-reverse-engineer](https://github.com/di-omics/plr-reverse-engineer) | Playbooks for 5 lab instruments without a published automation API, each with its own evidence and validation status. |

### Autonomous labs

| Project | What you can inspect |
| --- | --- |
| [autonomous-lab](https://github.com/di-omics/autonomous-lab) | A 4-stage evaluation of whether a workflow can go from hypothesis to evidence. It identifies where the loop breaks. |
| [agentic-lab-guide](https://github.com/di-omics/agentic-lab-guide) | A guide to agent-driven instruments, starting with the Hamilton STAR and STARlet in simulation. [Read the guide](https://di-omics.github.io/agentic-lab-guide/). |
| [plr-lab-world](https://github.com/di-omics/plr-lab-world) | 9 simulated lab stations, 1 example each, sorted by whether the instrument is already decoded in PyLabRobot, has a maker SDK, or still needs decoding. A [replay page](https://di-omics.github.io/plr-lab-world/replay.html) plays all 27 recorded simulated runs step by step, and a small cell-assay loop reuses 6 of the station simulators, with a Rhodamine B dye check ([watch a run](https://di-omics.github.io/plr-lab-world/loop.html)). Nothing ran on a physical instrument. |

### Evals and evaluation notes

| Project | What you can inspect |
| --- | --- |
| [lab-automation-evals](https://github.com/di-omics/lab-automation-evals) | Liquid-handling tasks for AI agents. Robot plans run on a simulated liquid handler and are graded on what ends up in the wells, with controls for every grader and a plate-reader grader meant for the same plan on a real robot; so far it has graded only simulated reads. |
| [star-assay-bench](https://github.com/di-omics/star-assay-bench) | A simulated Hamilton STARlet bench for 1 judgment call in HTRF IP-One and cAMP assays: after a suspect well, spend the 1 extra well on a repeat or on a new condition. Execution is graded well by well on what ends up in the wells, and the decision is scored against 2 blinded replicate plates. On IP-One a small trained RL policy tied a written rule; on cAMP it was about 3 points worse. 2 more comparisons ask which well to run next and when a repeat is worth the well. No AI agent has taken the test yet. Every reading is simulated. |
| [flex-assay-bench](https://github.com/di-omics/flex-assay-bench) | An Opentrons Flex bench for receptor-signaling assays (IP-One, cAMP, beta-arrestin): 10 protocols, a seeded per-well simulator, a digital twin, and a benchmark for telling a handling error from a genuine dose response. On 128 held-out simulated cases written rules score 0.844 against a ceiling of 1.0. No model has been run on it, and none of these 10 protocols has run on a robot yet. 4 protocols from a companion plan ran on a real Flex with dye and water: 9 runs, 6 finished. [Open the twin](https://di-omics.github.io/flex-assay-bench/twin/) / [Sim to real](https://di-omics.github.io/flex-assay-bench/sim-to-real/). |
| [benchmarks](https://github.com/di-omics/benchmarks) | July 2026 evaluation notes for 6 lab automation and omics projects. Its status labels date from July 2026; each project's own README is the current record. |

<a name="robotics-and-vision"></a>

## Robotics

### Robot benchmarks and studies

| Project | What you can inspect |
| --- | --- |
| [robot-lab-handling](https://github.com/di-omics/robot-lab-handling) | 2 simulated robot arms attempt everyday lab chores. The simulator scores where the labware ends up. The [YAM benchmark](https://di-omics.github.io/robot-lab-handling/yam/) compares Astra 6.3 and 6.2 on the same 20 plate layouts. |
| [lab-in-the-loop](https://github.com/di-omics/lab-in-the-loop) | A progress report that brings the robot handoffs, the Flex dye runs and the OpenRSI simulations together, with all 40 recordings of the plate comparison. [Read it](https://di-omics.github.io/lab-in-the-loop/). |
| [robot-lab-judge](https://github.com/di-omics/robot-lab-judge) | A small open-weight vision model judges those chores zero-shot from camera pictures and scores about a coin flip on the development scenes. The test split is still sealed. |
| [robot-policy-evals](https://github.com/di-omics/robot-policy-evals) | A study plan for measuring how choosing and reporting a checkpoint on the same episodes biases its score. |
| [liquid-policy-robustness](https://github.com/di-omics/liquid-policy-robustness) | A simulated robot-arm study comparing liquid neural networks, MLPs, and LSTMs under sensor noise. The noise sweep is pending. |

### Simulation, vision and tools

| Project | What you can inspect |
| --- | --- |
| [plr-lab-robot](https://github.com/di-omics/plr-lab-robot) | A PyLabRobot arm simulator with eye-in-hand vision and checks on manipulation tasks. |
| [lab-cv](https://github.com/di-omics/lab-cv) | Bench and microscopy vision demos scored blind against known synthetic ground truth. |
| [awesome-wetlab-cv](https://github.com/di-omics/awesome-wetlab-cv) | A reading and tools list for lab computer vision, microscopy, and cell tracking. |
| [robotics-devkit](https://github.com/di-omics/robotics-devkit) | Development tools and a project template for moving robot code through simulation and hardware testing. |

## Reinforcement learning and ML

| Project | What you can inspect |
| --- | --- |
| [drugdev-gym](https://github.com/di-omics/drugdev-gym) | 10 simulated drug-development environments. Each reward is validated like an assay: the expert protocol and every single-mistake trap run on the same seeds, and a card shows which mistakes the reward can see. |
| [longevity-rl](https://github.com/di-omics/longevity-rl) | 2 simulated benchmarks test how a planner selects batches and how a policy interprets 8 aging clocks. |
| [ml-design-loops](https://github.com/di-omics/ml-design-loops) | Simulated design and assay-optimization loops, including how predictions are accepted, rejected, or sent for review. |
| [ml-foundations](https://github.com/di-omics/ml-foundations) | A PyTorch lab notebook with controlled FashionMNIST training experiments. |

## Hackathons

| Project | What you can inspect |
| --- | --- |
| Butterfly Effect (team project) | Won the past.dev challenge at the Iterate AI Research Hackathon, November 2026, for forecasting GPU rental prices. I contributed the critic that decided which changes to keep. [Watch the demo](https://www.youtube.com/watch?v=oh6KsCcu3P0). |
| [bay-hack](https://github.com/di-omics/bay-hack) | TubeProof checks that a tube is open before allowing the next simulated liquid-handling step. [Try the walkthrough](https://di-omics.github.io/bay-hack/). |
| [someplace](https://github.com/di-omics/someplace) | A concept and pitch page for a voice companion inside a generated world, from Hack with VoiceOS. |
