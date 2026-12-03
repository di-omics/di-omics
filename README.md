# Di Hu

**I bridge the embodiment gap in the lab. I turn bench expertise into robotic workflows and build benchmarks to see which steps run reliably enough to scale.**

I build agent tools for lab instruments, RL environments, evals and robot benchmarks for biology, and I check each score the way a wet lab checks an assay: controls that separate, traps that fail, repeats that agree. Did the robot actually load the plate? Did the agent choose the right analysis? Would the reward catch the mistake a bench scientist would catch?

[Project results](#project-results) / [Projects by theme](PROJECTS.md) / [The argument behind the work](THESIS.md) / [LinkedIn](https://www.linkedin.com/in/di-hu-phd-4049401a5/)

I earned my PhD at Oxford, co-first-authored [a paper in *Nature Communications*](https://doi.org/10.1038/s41467-025-58137-2) and co-authored [3 more, in *Developmental Cell*, *Nature Metabolism* and *Nature Communications*](https://github.com/di-omics/agentic-science-evals#papers). I turned analysis decisions from these 4 papers into 18 evaluation tasks for AI agents: 6 in [epigenomics-evals](https://github.com/di-omics/epigenomics-evals) and 12 in [agentic-science-evals](https://github.com/di-omics/agentic-science-evals). My background is in wet-lab work, single-cell and low-input genomics, automation, and ML. Most recently I built an automated biology lab from an empty bench in 3 weeks: more than 10x daily compound testing, and assay CV from about 6% to under 1%.

In November 2026, my team Butterfly Effect won the past.dev challenge at the Iterate AI Research Hackathon for forecasting GPU rental prices. I contributed the critic that decided which changes to keep. It compared forecasts across 46 past dates and raised the bar with each trial. [Watch the demo](https://www.youtube.com/watch?v=oh6KsCcu3P0).

## Highlights

<p>
<a href="https://github.com/di-omics/plr-mcp"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/highlight-1-dark.svg"><img src="assets/highlight-1-light.svg" width="24%" alt="16 MCP tools for 4 lab instruments, on PyLabRobot, simulation first. plr-mcp"></picture></a>
<a href="https://github.com/di-omics/drugdev-gym"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/highlight-2-dark.svg"><img src="assets/highlight-2-light.svg" width="24%" alt="10 environments: RL for drug development, each reward checked like an assay. drugdev-gym"></picture></a>
<a href="https://github.com/di-omics/sc-zprime"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/highlight-3-dark.svg"><img src="assets/highlight-3-light.svg" width="24%" alt="1,041 of 1,041 verdicts reproduced by an independent grader of 2 public benchmarks. sc-zprime"></picture></a>
<a href="https://github.com/di-omics/autonomous-lab"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/highlight-4-dark.svg"><img src="assets/highlight-4-light.svg" width="24%" alt="4 stages of a closed loop, computed: it names which ones break. autonomous-lab"></picture></a>
</p>

- **Can an AI agent run lab instruments safely?** I built an MCP server for PyLabRobot that gives any MCP client 16 tools for a liquid handler, a plate reader, a thermocycler and a heater-shaker. It runs in simulation by default, and on a real liquid handler nothing moves until a call passes `home=true` or `confirm=true`. With a run record on, a call retried under the same action ID runs at most once: it replays the recorded result, or, when the first try may have moved liquid, holds the run for a person. A scientist's judgment call is a tool too: on the 95 dose-response rows it flagged in 3 simulated assays, the second-plate call ran 51 second plates and reported 67 midpoints, all within 2-fold of the simulator's true value, where reporting the first fits that fell inside the doses gave 53 right and 9 wrong. Nothing in it has run on a physical STAR yet. [plr-mcp](https://github.com/di-omics/plr-mcp) / [The second-plate call](https://github.com/di-omics/plr-mcp/blob/main/docs/expert-calls.md)
- **Can a reward teach what a bench scientist knows?** I built 10 simulated drug-development environments and paired each of 53 bench rules with traps that break only that rule. Of the 62 rule-trap pairs scored, the reward ranks the expert protocol above the trap on at least 90% of seeds in 30, only on average in 27, and cannot tell them apart in 5. Given only the reward, a cross-entropy search over 11 dose-response settings ended on designs that follow 6 of the 7 checkable rules, in each of its 2 runs. 52 of the 53 rules are still drafts seeded from general bench practice, and none has been confirmed by an expert yet. A sister repo applies the same design to longevity research. [Drug-development environments](https://github.com/di-omics/drugdev-gym) / [Longevity environments](https://github.com/di-omics/longevity-rl)
- **Can we trust the grader?** My independent grader agrees with the published verdict on all 1,041 graded runs from 2 public agent benchmarks: 273 of 273 on scBench and 768 of 768 on SpatialBench, both from LatchBio. On scBench, 3 repeat runs of the same agent split between pass and fail in 33 of 91 task-config pairs, and on differential expression the per-cell rank test, which the task notes expect to fail, still landed inside the pass window in 13 of the 19 runs that used it. Run as code on the public data, that test passes or fails depending on 1 normalization setting. [sc-zprime](https://github.com/di-omics/sc-zprime) / [Controls run as code](https://github.com/di-omics/sc-controls)
- **Does a new model of cell responses beat simple averages?** I tested CellGemma, an open model that predicts how human cells respond to drugs and gene changes, on 20 K562 knockdowns from the Virtual Cell Challenge's held-out lists, scored against real Perturb-seq data, with the plan and scorer committed before the run. Its predicted changes matched the real ones less well (average correlation 0.110) than the average shift it ships with (0.152) or the mean of 2,128 other knockdowns (0.170), and both gaps have 95% intervals below 0. It is a small test of an 8-bit copy on a laptop, not a replication of the model's own benchmark. [cellgemma-knockdown-check](https://github.com/di-omics/cellgemma-knockdown-check)
- **What does a robot actually finish?** On 15 simulated lab chores, 3 layouts each, the frozen scoring rules credited Dream-1, a general robot model from Dream Labs, with 7 passes in 45 task-layout pairs and none on the 6 plate chores; 2 of the 7 rest on a reading choice, including a handover that never happened. On the 4 instrument-tending chores added since, Dream-1 passed 0 of 12 task-layout pairs. A companion project asks whether a vision model can judge 10 of these chores from camera pictures alone. [Run table](https://github.com/di-omics/robot-lab-handling/blob/main/runs/2026-11-18-zero-shot/results.md) / [Vision judges](https://github.com/di-omics/robot-lab-judge)
- **Can an AI agent run the experiment, not just analyze it?** Public benchmarks for biology agents mostly grade data analysis. In 3 of my 9 liquid-handling tasks, the agent writes a robot plan and the grader runs it on a simulated liquid handler, checking what ends up in the wells; 100 scripted controls check the graders. The instruments and the loop behind these tasks are in the path below. [Lab automation evals](https://github.com/di-omics/lab-automation-evals)

## From an instrument to an agent-run experiment

The lab side of this work is one path, with a public repository for each step.

1. **Get the instrument talking.** For instruments with no published automation API: capture the vendor software's traffic, decode it, and replay it behind safety guards. Playbooks for 5 instruments so far; none of their command sets is decoded yet. [plr-reverse-engineer](https://github.com/di-omics/plr-reverse-engineer)
2. **Give the agent one interface.** A liquid handler, a plate reader, a thermocycler and a heater-shaker as tools any MCP client can call. Simulation by default; on a real liquid handler nothing moves until a tool call passes `home=true` or `confirm=true`. [plr-mcp](https://github.com/di-omics/plr-mcp)
3. **Add the scientist's judgment, then check the liquid.** A step-by-step guide from first contact with a liquid handler to tunable liquid-handling parameters and a dye plate that is read, scored and used to readjust. The example reads are synthetic. [Agentic Lab Guide](https://di-omics.github.io/agentic-lab-guide/)<br>1 judgment call is now a plr-mcp tool too: a written rule decides when a dose-response curve needs a second plate at higher or lower doses, plans the liquid-handling steps, and reports that curve's midpoint only if the second plate passes its checks. It runs only in simulation, and its limits have not been tested on real plates. [The second-plate call](https://github.com/di-omics/plr-mcp/blob/main/docs/expert-calls.md)
4. **Close the loop and name where it breaks.** Computes whether a lab can go from hypothesis to evidence across 4 stages, with QC gates, scheduling and provenance. [autonomous-lab](https://github.com/di-omics/autonomous-lab)
5. **Grade the agent on the run, not only on the analysis.** 9 liquid-handling tasks whose graders are checked by 100 scripted controls. In 3 of them, the written protocol leaves out the QC checks a scientist would add, so the agent has to work out when to read the plate, on a simulated reader, and what to do when a read is off ([how a checkpoint is graded](https://github.com/di-omics/lab-automation-evals/blob/main/docs/CHECKPOINTS.md)). [lab-automation-evals](https://github.com/di-omics/lab-automation-evals)
6. **Hold the science to the same bar.** 18 analysis decisions from 4 papers I co-authored, as evaluation tasks, each with scripted controls that test its grader: 6 in [epigenomics-evals](https://github.com/di-omics/epigenomics-evals), 12 in [agentic-science-evals](https://github.com/di-omics/agentic-science-evals)

### Recorded simulations

- **Analytical instruments.** Start with 4 samples at HPLC screening and follow the selected samples through LC-MS and NMR. See how the workflow catches a swapped vial and when a lost reply needs an operator. [View the run](https://di-omics.github.io/agentic-lcms-hplc-nmr/demo/) / [Repository](https://github.com/di-omics/agentic-lcms-hplc-nmr)
- **Lab stations.** Replay 27 runs across 9 simulated instrument stations. Each station has a clean run, a lost reply and an instrument error. [Replay the runs](https://di-omics.github.io/plr-lab-world/replay.html) / [Repository](https://github.com/di-omics/plr-lab-world)
- **A closed loop.** The simulators of 6 of these stations also run a small cell-assay loop under a scripted agent. When 1 pipetting channel delivers 40% too little, the replicates, Z-prime and plate controls all look fine, yet the loop's statistical model misjudges at least 1 compound family in 100 of 100 simulated runs. A Rhodamine B dye check before cells and again before results count brings that to 6 of 100, about the rate with nothing wrong. [Watch a run](https://di-omics.github.io/plr-lab-world/loop.html) / [Read the loop](https://github.com/di-omics/plr-lab-world/tree/main/loop)

Most of the public work here runs in simulation, and each repository says so.

<details>
<summary><b>What is simulated and what is not</b></summary>

Every public result here is simulated unless its README says otherwise. The run cards from supervised runs on physical instruments are kept privately, and no wet end-to-end biological result is claimed in these repositories yet.

</details>

## Project results

<details>
<summary><b>Scientific benchmarks</b></summary>

| Project | Question | Result so far |
| --- | --- | --- |
| [sc-controls](https://github.com/di-omics/sc-controls) | Do a benchmark task's own controls separate when they are run as code? | 1 scBench task of 195, on the public copy of its data: not cleanly. The method the task notes call correct passes and the per-cell t-test, which they call incorrect, fails. The per-cell Wilcoxon, which they also call incorrect, passes at 1 common normalization setting (26 genes inside the window) and fails at another (12 genes outside), and pseudobulk without the donor term, which the notes do not name, fails by 12 genes |
| [epigenomics-evals](https://github.com/di-omics/epigenomics-evals) | Can a published paper be turned into evaluation tasks for AI agents, each with controls that test its grader? | 6 tasks from 1 paper I co-first-authored, in LatchBio's public eval format. The windows were set so that the 25 scripted correct analyses pass and the 18 scripted wrong ones fail; no held-out control is reported yet. Independent work, not part of EpiBench. No person has reviewed the controls or the answer keys yet |
| [agentic-science-evals](https://github.com/di-omics/agentic-science-evals) | Does the same method (tasks from a paper, each with controls that test its grader) carry over to other papers and other kinds of data? | 12 tasks from 3 more papers I co-authored, 4 per paper, in LatchBio's public eval format. The windows were set so that the 56 scripted correct analyses pass and the 16 scripted wrong ones fail, under 2 graders; 15 of the 16 wrong ones miss by 1.6 to 16 times the tolerance and the 16th fails on its multiple-choice answer, and no held-out control is reported yet. 1 run per model and task: Claude Opus 5.5 passed 12 of 12, Sonnet 5.5 11 of 12 and Haiku 5.5 6 of 12. The tasks set a 15-minute limit that was not enforced; 2 of the Opus passes ran past it, so within it the counts are Sonnet 11, Opus 10 and Haiku 6. 6 of the 12 tasks were passed by all 3 models, so the set is not yet hard, and 1 run each cannot tell 12, 11 and 10 of 12 apart. The tasks were written with Opus 5.5, which may favor its own style of analysis, and the papers are public, so a model may recall them. Independent work, not affiliated with LatchBio. No person has reviewed the answer keys, the windows or the controls yet |
| [lab-automation-evals](https://github.com/di-omics/lab-automation-evals) | Can an AI agent run lab work, not just analyze the data afterwards? | 9 liquid-handling tasks; in the 3 planning tasks the agent's robot plan runs on a simulated liquid handler and is graded by what ends up in the wells, and in the 3 newest the agent must also add its own QC reads. 100 of 100 scripted controls behave as expected. On the first 6 tasks, 1 run per task by Claude Opus 5.5, blind by instruction only, passed all 6, so those are fair but not yet hard; no agent has run the 3 newest. No person has reviewed the tasks or the keys yet |
| [cellgemma-knockdown-check](https://github.com/di-omics/cellgemma-knockdown-check) | Does a new open model of cell responses beat simple averages on gene knockdowns from a challenge's held-out lists? | A test on 20 K562 knockdowns from the Virtual Cell Challenge's held-out lists, scored against real Perturb-seq data, with its plan and scorer committed before the run; the commits went public with the results. Google's CellGemma (average correlation 0.110 with the real change) scored below both the average shift it ships with (0.152) and the average of 2,128 other knockdowns (0.170), and the right-gene test did not pass. A small proof of concept on a laptop, not a replication of Google's benchmark |

</details>

<details>
<summary><b>Reinforcement learning</b></summary>

| Project | Question | Result so far |
| --- | --- | --- |
| [drugdev-gym](https://github.com/di-omics/drugdev-gym) | Can the context in bench scientists' heads be captured in a form a model can hill-climb on, with the reward proven true before it is scaled? | v0.1, 10 simulated environments. The reward teaches 30 of 62 scored rule-trap pairs outright and 27 more on average, and is blind to 5. No language-model results are published yet, and nothing has touched hardware, cells, or compounds |
| [longevity-rl](https://github.com/di-omics/longevity-rl) | Does planning improve batch selection? Can a policy tell when simulated aging clocks are misleading? | 2 simulated benchmarks with a hidden truth. So far, 2-round planning finds no more hits than a greedy ranking (41.42 against 42.05 per campaign, over 100 campaigns), and the model-based policy does not beat the scripted reference (0.763 against 0.890 over 16 trials). [Batch results](https://github.com/di-omics/longevity-rl#few-shot-batch-selection) / [Clock results](https://github.com/di-omics/longevity-rl#aging-clock-benchmark) |

</details>

<details>
<summary><b>Instrument simulations</b></summary>

| Project | Question | Result so far |
| --- | --- | --- |
| [agentic-lcms-hplc-nmr](https://github.com/di-omics/agentic-lcms-hplc-nmr) | Can an agent ask for LC-MS, HPLC and NMR measurements through the vendor software and get back a result it can trust, without sending instrument parameters? | 1 simulated round ([run page](https://di-omics.github.io/agentic-lcms-hplc-nmr/demo/)): 4 hits through purity, plasma stability and NMR, with 4 faults planted on purpose (a swapped vial, 2 lost replies, a drifted shim). The swapped vial is not injected, a lost reply is found in the vendor queue so nothing runs twice, a batch that never arrives goes to a person, and the out-of-limit NMR spectrum is not used. 54 tests. Everything is simulated: the vendor call names and XML names are placeholders until bound to the licensed libraries, and nothing has run against real vendor software |
| [plr-lab-world](https://github.com/di-omics/plr-lab-world) | How does software reach each instrument of a lab hall: already decoded in PyLabRobot, through the maker's SDK, or not yet decoded? | 9 simulated stations, 1 PyLabRobot example each. All 27 runs (9 stations x 3 cases: clean, lost reply, instrument error) are recorded and [replay step by step](https://di-omics.github.io/plr-lab-world/replay.html). Nothing here ran on a physical instrument, and every volume, position, temperature and timing is a made-up round number |

</details>

<details>
<summary><b>Robotics and vision</b></summary>

| Project | Question | Result so far |
| --- | --- | --- |
| [robot-lab-handling](https://github.com/di-omics/robot-lab-handling) | How far does a general robot model get on everyday lab handling when it is only told what to do? | In the first simulated batch, the frozen rules credited Dream-1 with 7 passes across 45 task-layout pairs. 2 of those passes depend on a reading choice ([deviations](https://github.com/di-omics/robot-lab-handling/blob/main/DEVIATIONS.md)): a handover the left hand never made, and a waste-bin pass on a retry after a refused instruction. All 18 layouts for the 6 plate tasks were scored as failures. On the 4 instrument-tending tasks added since, Dream-1 passed 0 of 12. |
| [robot-lab-judge](https://github.com/di-omics/robot-lab-judge) | From camera pictures alone, can a vision model tell whether a robot's lab chore passed? | 475 simulated development scenes of 10 chores. Zero-shot, a small open-weight model says PASS to most scenes, failed or not, and scores about a coin flip (0.47 to 0.51 balanced accuracy). A linear probe, a test of the pictures and not a judge, fitted on scenes from the same simulator, reaches 0.95, so the pictures hold the answer. The probe drops to between 0.70 and 0.81 when the pictures are lightly compressed, shifted by 3 pixels, or both. The sealed test split is unscored |

</details>
