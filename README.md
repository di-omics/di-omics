# Di Hu

**I bridge the embodiment gap in the lab. I turn bench expertise into robotic workflows and build benchmarks to see which steps run reliably enough to scale.**

I build agent tools for lab instruments, RL environments, evals and robot benchmarks for biology, and I check each score the way a wet lab checks an assay: controls that separate, traps that fail, repeats that agree. Did the robot actually load the plate? Did the agent choose the right analysis? Would the reward catch the mistake a bench scientist would catch?

- Most recently I built **an automated biology lab from an empty bench in 3 weeks**: more than 10x daily compound testing, and assay CV from about 6% to under 1%.
- I earned my **PhD at Oxford**, co-first-authored [a paper in *Nature Communications*](https://doi.org/10.1038/s41467-025-58137-2) and co-authored [3 more, in *Developmental Cell*, *Nature Metabolism* and *Nature Communications*](https://github.com/di-omics/agentic-science-evals#papers). My background is in wet-lab work, single-cell and low-input genomics, automation, and ML.
- In November 2026, my team Butterfly Effect **won the past.dev challenge** at the Iterate AI Research Hackathon for forecasting GPU rental prices. I contributed the critic that decided which changes to keep. It compared forecasts across 46 past dates and raised the bar with each trial. [Watch the demo](https://www.youtube.com/watch?v=oh6KsCcu3P0)

[Biology](#biology) / [Agentic analysis](#agentic-analysis) / [Lab automation](#lab-automation) / [Robotics](#robotics) / [Project results](#project-results) / [Projects by theme](PROJECTS.md) / [The argument behind the work](THESIS.md) / [LinkedIn](https://www.linkedin.com/in/di-hu-phd-4049401a5/)

**New in December 2026, all 3 in simulation**

<p>
<a href="https://di-omics.github.io/autonomous-lab-instruments/#hall"><img src="assets/openrsi-hall.jpg" width="32%" alt="OpenRSI instrument hall: 775 catalog entries drawn in 3D across 17 aisles"></a>
<a href="https://di-omics.github.io/autonomous-lab-instruments/functional-units/"><img src="assets/openrsi-workcells.jpg" width="32%" alt="OpenRSI simulated workcells: 1 lab with a shared central workbench and 2 side benches"></a>
<a href="https://di-omics.github.io/robot-lab-handling/yam/"><img src="assets/yam-benchmark.jpg" width="32%" alt="YAM benchmark: plates set down securely on 20 matched layouts, Astra 6.3 13 of 20 and Astra 6.2 4 of 20"></a>
</p>

- **[OpenRSI instrument hall](https://di-omics.github.io/autonomous-lab-instruments/#hall)**: 775 catalog entries in 3D, each with a simulated twin and what is publicly documented about its software interfaces.
- **[5 OpenRSI workcells](https://di-omics.github.io/autonomous-lab-instruments/functional-units/)**: 1 simulated lab and 5 studies that share its instruments.
- **[YAM benchmark](https://di-omics.github.io/robot-lab-handling/yam/)**: Astra 6.3 and 6.2 each place a plate with 2 robot arms, on the same 20 layouts. 6.3 set 13 down securely, 6.2 set 4.

<p>
<a href="https://github.com/di-omics/epigenomics-evals"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/highlight-1-dark.svg"><img src="assets/highlight-1-light.svg" width="24%" alt="Biology: 12 analysis decisions from a paper I co-first-authored, as tasks for AI agents. epigenomics-evals"></picture></a>
<a href="https://github.com/di-omics/sc-zprime"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/highlight-2-dark.svg"><img src="assets/highlight-2-light.svg" width="24%" alt="Agentic analysis: 1,041 of 1,041 verdicts reproduced by an independent grader of 2 public benchmarks. sc-zprime"></picture></a>
<a href="https://github.com/di-omics/plr-mcp"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/highlight-3-dark.svg"><img src="assets/highlight-3-light.svg" width="24%" alt="Lab automation: 16 MCP tools in 1 server for 4 lab instruments, on PyLabRobot, simulation first. plr-mcp"></picture></a>
<a href="https://github.com/di-omics/robot-lab-handling"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/highlight-4-dark.svg"><img src="assets/highlight-4-light.svg" width="24%" alt="Robotics: 19 lab-handling tasks for 2 robot arms in simulation, with recorded model results. robot-lab-handling"></picture></a>
</p>

**Start here: [plr-mcp](https://github.com/di-omics/plr-mcp)**, an MCP server that lets any MCP client call a liquid handler, a plate reader, a thermocycler and a heater-shaker through PyLabRobot. All 4 run in simulation; only the liquid handler has a hardware path, and it has not run on an instrument yet. [Where it fits](#2-give-the-agent-a-single-interface)

## 4 areas, 1 thread

Each area has a benchmark, and each benchmark is itself checked: with scripted controls, an independent regrade, or repeat runs.

| Area | What is here | How it is checked | Ran on |
| --- | --- | --- | --- |
| **[Biology](#biology)** | 24 analysis decisions from 4 papers I co-authored, and 53 bench rules (52 still drafts) in 10 simulated drug-development environments | Scripted correct and wrong analyses that each grader must tell apart, and traps that each break only 1 rule | Real public data, and simulated environments |
| **[Agentic analysis](#agentic-analysis)** | An independent grader for 2 public agent benchmarks, 3 Claude models run on 12 of my tasks, and a replay benchmark for 1 choice in a screen (repeat a reading or test something new), with a small RL pilot and a scaling run | 1,041 of 1,041 published verdicts reproduced; on scBench, 3 repeat runs split between pass and fail in 33 of 91 task-config pairs; the replay is scored on a plate no rule saw, against a fixed baseline and a known-truth ceiling | Real public data |
| **[Lab automation](#lab-automation)** | The OpenRSI instrument hall (775 catalog entries, a simulated twin for each, 5 workcells), a 16-tool MCP server for 4 lab instruments on PyLabRobot, 5 more tools for HPLC, LC-MS and NMR, and a small cell-assay loop | 9 liquid-handling tasks with 100 scripted controls, and a dye check that brings runs misjudged after a silent pipetting fault from 100 of 100 to 6 of 100 | Simulation; the hardware runs are listed below |
| **[Robotics](#robotics)** | 19 lab-handling tasks for 2 robot arms, and 2 Astra models compared on 20 matched plate layouts | Each task's scoring is tested on a scripted correct run and on look-alike failures before any model runs; the frozen rules then credited a general robot model with 7 passes in 45 task-layout pairs, then 0 in 12 | Simulation |

**What ran where**

- **On real instruments:** a public [evidence manifest](https://github.com/di-omics/autonomous-lab/tree/main/evidence) records 11 operations as passed on physical instruments with a person watching, none with liquid: 4 on a liquid handler, 1 plate handoff onto a heater-shaker, 3 on a thermocycler and 3 on a plate reader. It also records 2 driver checks that passed without touching an instrument, and 1 plate-reader read that failed; that reader has not returned a reading yet. All of these ran from PyLabRobot scripts, not through plr-mcp, and the run cards are kept privately. The whole-genome deck choreography ran end to end on an Opentrons Flex ([ot-flex-automation](https://github.com/di-omics/ot-flex-automation)), 4 assay protocols ran on a Flex with dye and water (9 runs, 6 finished, no plate read: [sim to real](https://di-omics.github.io/flex-assay-bench/sim-to-real/)), and an OT-One driver's tip pickup was measured on a bench unit ([opentrons-drivers](https://github.com/di-omics/opentrons-drivers)). No wet end-to-end biological result is claimed in these repositories yet.
  - The automated biology lab at the top of this page: I built it at my last company, and its code and data stay there.
- **On real public data:** the 24 paper decisions, the regrade of the 2 public agent benchmarks, the controls run on 1 of their tasks, the CellGemma test, and the drug-screen replay with its RL pilot and scaling run.
- **In simulation only:** every other result here, unless its README says otherwise. That includes the OpenRSI hall with its twins and workcells, plr-mcp, the HPLC, LC-MS and NMR tools, the cell-assay loop, the liquid-handling tasks, the drug-development environments and both robot arms.

## Biology

What a scientist knows at the bench and in the analysis, written down so that an agent, a reward or a model can be graded against it.

**24 analysis decisions from 4 papers I co-authored, as evaluation tasks for AI agents**: 12 in [epigenomics-evals](https://github.com/di-omics/epigenomics-evals) and 12 in [agentic-science-evals](https://github.com/di-omics/agentic-science-evals), each with scripted controls that test its grader. The grading windows were set with those controls, and no held-out control is reported yet.

2 of those decisions: whether to keep duplicate reads in a CUT&Tag library with a 96.4% duplication rate, and whether a default QC cutoff should remove 52 of the 71 cells in a cluster found only in the treated embryos.

**10 simulated drug-development environments that pair each of 53 bench rules with traps that break only that rule.** Of the 62 rule-trap pairs scored, the reward ranks the expert protocol above the trap on at least 90% of seeds in 30, only on average in 27, and cannot tell them apart in 5.

Given only the reward, a cross-entropy search over 11 dose-response settings ended on designs that follow 6 of the 7 checkable rules, in each of its 2 runs. 52 of the 53 rules are still drafts seeded from general bench practice, and none has been confirmed by an expert yet. A sister repo applies the same design to longevity research. [drugdev-gym](https://github.com/di-omics/drugdev-gym) / [Longevity environments](https://github.com/di-omics/longevity-rl)

**A test of CellGemma, an open model of cell responses: it did not beat simple averages.** On 20 K562 knockdowns from the Virtual Cell Challenge's held-out lists, its predicted changes matched real Perturb-seq data less well (average correlation 0.110) than the average shift it ships with (0.152) or the mean of 2,128 other knockdowns (0.170).

Both gaps have 95% intervals below 0, and the plan and scorer were committed before the run. It is a small test of an 8-bit copy on a laptop, not a replication of the model's own benchmark. [cellgemma-knockdown-check](https://github.com/di-omics/cellgemma-knockdown-check)

Sequencing workflows for robots, and synthetic omics demos, are listed under [Omics workflows](PROJECTS.md#omics-workflows).

## Agentic analysis

AI agents graded on real analysis decisions and on 1 experiment choice, and the benchmarks that grade them checked like assays.

**My independent grader agrees with all 1,041 published verdicts of 2 public agent benchmarks**: 273 of 273 on scBench and 768 of 768 on SpatialBench, both from LatchBio. The published runs cover the public example tasks: 6 of scBench's 195 and 16 of SpatialBench's 159. On scBench, 3 repeat runs of the same agent split between pass and fail in 33 of 91 task-config pairs.

On differential expression, the per-cell rank test, which the task notes expect to fail, still landed inside the pass window in 13 of the 19 runs that used it. Run as code on the public data, that test passes or fails depending on 1 normalization setting. [sc-zprime](https://github.com/di-omics/sc-zprime) / [Controls run as code](https://github.com/di-omics/sc-controls)

**On 12 of my own tasks, with 1 run per model and task, Claude Opus 5.5 passed 12 of 12, Sonnet 5.5 11 of 12 and Haiku 5.5 6 of 12.** 2 of the Opus passes ran past the tasks' 15-minute limit, which was not enforced, so within it the counts are Sonnet 11, Opus 10 and Haiku 6. 1 run each cannot tell these apart, and 6 of the 12 tasks were passed by all 3 models. [Agent runs](https://github.com/di-omics/agentic-science-evals#agent-runs)

**A replay benchmark for 1 choice in a screen: repeat a surprising reading, or test something new.** It replays the drug and cell line pairs of the public PRISM screen that were read on all 3 replicate plates, so both choices replay measurements that really happened. A rule spends 384 wells on 1 cell line with 384 drugs, so every repeat leaves a drug untested, and it is scored on a plate it never saw: 0 means no better than not screening.

On 20 cell lines that a coding agent never saw, never repeating scored 0.150, repeating every surprising reading 0.154, the rule the agent wrote before running anything 0.200, and its revision after 1 cell line 0.216; knowing every drug's true effect would score 0.370. This is v0: 1 dataset at 1 dose, 1 agent run, 1 model. [retest-or-explore](https://github.com/di-omics/retest-or-explore)

**In an RL pilot on the same replay, the coding agent's revised rule still beat a small trained policy.** A 256-parameter policy was trained on 295 cell lines and scored on 60 others, with the split frozen before any training and every rule's wells scored through the same prediction step. Over 3 seeds its mean score went from 0.279 untrained to 0.305 after 4,096 training episodes, with a dip to 0.236 at 256. That edged past the fixed rule (0.298) and stayed below the agent's rule (0.316) on every seed.

At 1,024 episodes, 2 of the 3 policies read half the library twice in 354 of their 360 campaigns, whatever the readings, and scored about the same as after 4,096 (0.302 and 0.306). So a high score here does not show that a policy learned when to retest. These scores use other cell lines and the shared prediction step, so they are not comparable with the ones above. [RL pilot](https://github.com/di-omics/retest-or-explore#rl-pilot) / [Full results](https://github.com/di-omics/retest-or-explore/blob/main/rl/out/results/RESULTS.md)

A scaling run then retrained the same policy design from scratch, with 4 seeds on 275 cell lines, and scored it on 80 lines never used for testing before. After 16,384 training episodes it scored 0.305, up from 0.299 at 4,096 and still rising. That is above never retesting (0.282) and the fixed rule (0.293), and still below the agent's rule (0.313). [Scaling RL](https://github.com/di-omics/retest-or-explore#scaling-rl)

A replay with no new training, designed after seeing the scaling results and run on the same 80 test lines, hands each of a campaign's 4 successive plates of 96 wells to either the scaling run's 4 policies at 16,384 episodes or the agent's rule. The agent's rule is furthest ahead after plate 1, yet who plans the last 2 plates matters most for the final gap of 0.0078. Averaged over every order of handing plates to the agent's rule, the wells chosen on plates 3 and 4 account for 0.0067 of that gap, and those on plates 1 and 2 for 0.0011. Every prediction comes from the agent's rule's own prediction step, which the policies were trained through, so only the choice of wells differs. [Where RL loses](https://github.com/di-omics/retest-or-explore#where-rl-loses)

## Lab automation

From an instrument to an agent-run experiment, in 5 steps.

### 1. Get the instrument talking

**The OpenRSI instrument hall: 775 catalog entries in 3D, each with a simulated twin and what is publicly documented about its software interfaces.** 286 entries have a documented device route and 481 are still unresolved. 287 have dedicated code (200 device-facing, 87 data readers), checked offline only. [Open the hall](https://di-omics.github.io/autonomous-lab-instruments/#hall) / [autonomous-lab-instruments](https://github.com/di-omics/autonomous-lab-instruments)

**5 simulated workcells, also part of OpenRSI**, show how cell assays, small molecules, Cell Painting, sequencing and flow cytometry could share the instruments of 1 lab. They are proposed layouts, not tested plate transfers or experimental results. [Explore the workcells](https://di-omics.github.io/autonomous-lab-instruments/functional-units/)

**Playbooks for 5 instruments with no published automation API**: capture the vendor software's traffic, decode it, and replay it behind safety guards. None of their command sets is decoded yet. [plr-reverse-engineer](https://github.com/di-omics/plr-reverse-engineer)

**9 simulated instrument stations, 1 example each**, sorted by whether the instrument is already decoded in PyLabRobot, has a maker SDK, or still needs decoding. Each station has a clean run, a lost reply and an instrument error, and all 27 runs replay step by step. [Replay the runs](https://di-omics.github.io/plr-lab-world/replay.html) / [plr-lab-world](https://github.com/di-omics/plr-lab-world)

### 2. Give the agent a single interface

**An MCP server for PyLabRobot that gives any MCP client 16 tools** for a liquid handler, a plate reader, a thermocycler and a heater-shaker. It runs in simulation by default, and on a real liquid handler nothing moves until a call passes `home=true` or `confirm=true`.

With a run record on, a call retried under the same action ID runs at most once: it replays the recorded result, or, when the first try may have moved liquid, holds the run for a person. Nothing in it has run on a physical STAR yet. [plr-mcp](https://github.com/di-omics/plr-mcp)

**5 MCP tools for HPLC, LC-MS and NMR**: the agent requests measurements by naming an approved method. In a recorded simulated round driven by a scripted planner, 4 samples start at HPLC screening and the selected ones go on through LC-MS and NMR; the workflow catches a swapped vial and shows when a lost reply needs an operator. Nothing has run against real vendor software. [View the run](https://di-omics.github.io/agentic-lcms-hplc-nmr/demo/) / [agentic-lcms-hplc-nmr](https://github.com/di-omics/agentic-lcms-hplc-nmr)

### 3. Add the scientist's judgment, then check the liquid

1 judgment call is now a plr-mcp tool too: a written rule decides when a dose-response curve needs a second plate at higher or lower doses, plans the liquid-handling steps, and reports that curve's midpoint only if the second plate passes its checks. It runs only in simulation, and its limits have not been tested on real plates. [The second-plate call](https://github.com/di-omics/plr-mcp/blob/main/docs/expert-calls.md)

**On the 95 dose-response rows the call flagged in 3 simulated assays, all 67 midpoints it reported were within 2-fold of the simulator's true value.** It ran 51 second plates; reporting the first fits that fell inside the doses instead gave 53 right and 9 wrong.

**A step-by-step guide to agent-driven instruments**, from first contact with a liquid handler to tunable liquid-handling parameters and a dye plate that is read, scored and used to readjust. The example reads are synthetic. [Agentic Lab Guide](https://di-omics.github.io/agentic-lab-guide/)

### 4. Close the loop and name where it breaks

**A 4-stage evaluation of whether a lab can go from hypothesis to evidence**, with QC gates, scheduling and provenance. It computes which stages break. [autonomous-lab](https://github.com/di-omics/autonomous-lab)

**A small cell-assay loop, run by a scripted agent on the simulators of 6 of the stations in step 1.** When 1 pipetting channel delivers 40% too little, the 4 replicates (all from that channel), Z-prime and the plate's 2 controls all look fine, yet the loop's statistical model misjudges at least 1 compound family in 100 of 100 simulated runs: the family on that channel reads about 1.5 times too weak.

A Rhodamine B dye check before cells and again before results count brings that to 6 of 100, about the rate with nothing wrong (6 to 7 of 100). The 100-run study applies the same rules without the station drivers. [Watch a run](https://di-omics.github.io/plr-lab-world/loop.html) / [Read the loop](https://github.com/di-omics/plr-lab-world/tree/main/loop)

### 5. Grade the agent on the run, not only on the analysis

**9 liquid-handling tasks for AI agents, with 100 scripted controls that check the graders.** In 7 of them (3 plans, 1 fix to a colleague's plan, and the 3 newest), the agent's robot plan runs on a simulated liquid handler and is graded by what ends up in the wells. An agent passed all of the first 6 tasks in 1 run each, so those are not yet hard.

In the 3 newest, the written protocol leaves out the QC checks a scientist would add, so the agent has to work out when to read the plate, on a simulated reader, and what to do when a read is off ([how a checkpoint is graded](https://github.com/di-omics/lab-automation-evals/blob/main/docs/CHECKPOINTS.md)). No agent has run those 3 yet. [lab-automation-evals](https://github.com/di-omics/lab-automation-evals)

**A simulated Hamilton STARlet bench for 1 judgment call in receptor-signaling assays (HTRF IP-One and cAMP).** A plate comes back with 1 suspect well that could be real biology or a liquid fault built to look like it, and there is 1 extra well: repeat that condition or measure a new one. Every run sends the same commands and only the liquid goes wrong, so execution is graded on what ends up in the wells, not on the commands.

So far only written rules and a small trained policy have taken the test; no AI agent has. On 2,000 simulated IP-One episodes, about half of them with a fault, repeating the suspect well and dropping the first reading beat the rule that repeats only what the instrument flags (error against 2 replicate plates: 63.9 against 81.4; lower is better). A written check for when to keep the first reading brought that to 61.6. A policy trained with reinforcement learning tied it on IP-One (61.3, mean of 4 seeds) and was about 3 points worse on cAMP. On healthy plates the flag rule did better, so the ranking depends on the assumed fault rate. Every reading is simulated: no real instrument or cells. [star-assay-bench](https://github.com/di-omics/star-assay-bench)

2 more comparisons run on the same simulator, on IP-One only. A policy that learns from the wells it chose picked a better next well than the strongest written rule (decision cost 1.000 against 1.052 per case), but the same model trained on randomly chosen wells got 80% of that gain. Asked when a repeat is worth the well, it learned to avoid the retests that lose, not to find the ones that win: its retests beat the same number on random cases and added nothing over never retesting. [Next well](https://github.com/di-omics/star-assay-bench#next-well-a-second-comparison) / [When to retest](https://github.com/di-omics/star-assay-bench#when-to-retest-a-third-comparison)

**An Opentrons Flex bench for a related call: is an unexpected dose response genuine or a handling error, and which 1 extra experiment would tell?** 10 protocols cover 4 receptor-signaling assays (IP-One, cAMP Gs and Gi, beta-arrestin) and a dyed-water dilution, with a seeded per-well simulator and a digital twin that replays all 10 on a 3D deck. For all 10, the commands the Opentrons engine produces match the simulator's strokes one for one, so the twin replays what the robot will be sent.

A policy sees the plate map, per-well camera volumes, a summary of the robot log and the reader data, makes the call and picks the extra experiment. On 128 held-out simulated cases, written rules score 0.844 and always answering "genuine" scores 0.621, against a ceiling of 1.0; the rules are right on 6 of the 8 kinds of case. No AI model has been run on it yet, and none of these 10 protocols has run on a robot. [Open the twin](https://di-omics.github.io/flex-assay-bench/twin/) / [flex-assay-bench](https://github.com/di-omics/flex-assay-bench)

**From simulation to a real Flex: 9 runs with dye and water, 6 finished.** 4 protocols from a companion plan ran: IP-One, cAMP Gs, beta-arrestin and plasma stability. All 2,158 commands in the robot's logs matched the simulation of the file that ran. A time model fitted on the real runs predicts each finished run's motion time within 13%, on runs it did not see. How much liquid reached each well was not measured. [Sim to real](https://di-omics.github.io/flex-assay-bench/sim-to-real/)

## Robotics

Robot arms on everyday lab handling, scored by where the labware ends up.

**On 20 matched layouts in simulation, Astra 6.3 placed 13 plates and Astra 6.2 placed 6.** Each model saw camera pictures and 1 sentence, moved 2 YAM arms, and had 1 attempt per layout. Both lifted every plate. When the tray floor also had to carry the plate, the counts were 13 and 4. For 13 against 6, an exact paired sign test gives p = 0.065. In 18 exploratory trials, neither model passed an instrument handoff, a cap-unscrewing test or a seal peel unaided. [Film, scores and 58 recordings](https://di-omics.github.io/robot-lab-handling/yam/)

**15 simulated lab chores, 3 layouts each: a general robot model, Dream-1, was credited with 7 passes in 45 task-layout pairs.** The frozen scoring rules gave it none on the 6 plate chores, and 2 of the 7 rest on a reading choice, including a handover that never happened.

On the 4 instrument-tending chores added since, Dream-1 passed 0 of 12 task-layout pairs. A companion project asks whether a vision model can judge 10 of these chores from camera pictures alone. [robot-lab-handling](https://github.com/di-omics/robot-lab-handling) / [Run table](https://github.com/di-omics/robot-lab-handling/blob/main/runs/2026-11-18-zero-shot/results.md) / [Vision judges](https://github.com/di-omics/robot-lab-judge)

**In a simulated plate reader handoff, a trained policy and a simple rule each got a read on 5 of 6 off-center starts, and only 1 of those stayed within the 0.5 mm tray-overlap limit.** A scripted arm sets a dry plate down off center on purpose, an overhead camera measures the offset, and the policy picks a shift; the scripted regrasp then uses the simulator's own plate position. In the featured run the plate went from 12.14 mm off center to 0.60 mm in 1 regrasp. In the other 4 reads the plate had already pushed into the reader's tray guides at the first set-down, before the camera check.

When the camera goes dark, no correction is made and the reader drawer is held open. This is simulation only, with 1 run per start, and the bench study planned in the repo has run 0 of its 204 trials. [Reader handoff report](https://di-omics.github.io/robot-lab-handling/)

Robot simulation, bench vision and tools are listed under [Robotics](PROJECTS.md#robotics).

## Project results

<details>
<summary><b>Biology and agentic analysis</b></summary>

| Project | Question | Result so far |
| --- | --- | --- |
| [sc-controls](https://github.com/di-omics/sc-controls) | Do a benchmark task's own controls separate when they are run as code? | 1 scBench task of 195, on the public copy of its data: not cleanly. The method the task notes call correct passes and the per-cell t-test, which they call incorrect, fails. The per-cell Wilcoxon, which they also call incorrect, passes at 1 common normalization setting (26 genes inside the window) and fails at another (12 genes outside), and pseudobulk without the donor term, which the notes do not name, fails by 12 genes |
| [epigenomics-evals](https://github.com/di-omics/epigenomics-evals) | Can a published paper be turned into evaluation tasks for AI agents, each with controls that test its grader? | 12 tasks from 1 paper I co-first-authored, in LatchBio's public eval format. The windows were set so that the 65 scripted correct analyses pass and the 71 scripted wrong ones fail; no held-out control is reported yet. Independent work, not part of EpiBench. No person has reviewed the controls or the answer keys yet |
| [agentic-science-evals](https://github.com/di-omics/agentic-science-evals) | Does the same method (tasks from a paper, each with controls that test its grader) carry over to other papers and other kinds of data? | 12 tasks from 3 more papers I co-authored, 4 per paper, in LatchBio's public eval format. The windows were set so that the 56 scripted correct analyses pass and the 16 scripted wrong ones fail, under 2 graders; 15 of the 16 wrong ones miss by 1.6 to 16 times the tolerance and the 16th fails on its multiple-choice answer, and no held-out control is reported yet. 1 run per model and task: Claude Opus 5.5 passed 12 of 12, Sonnet 5.5 11 of 12 and Haiku 5.5 6 of 12. The tasks set a 15-minute limit that was not enforced; 2 of the Opus passes ran past it, so within it the counts are Sonnet 11, Opus 10 and Haiku 6. 6 of the 12 tasks were passed by all 3 models, so the set is not yet hard, and 1 run each cannot tell 12, 11 and 10 of 12 apart. The tasks were written with Opus 5.5, which may favor its own style of analysis, and the papers are public, so a model may recall them. Independent work, not affiliated with LatchBio. No person has reviewed the answer keys, the windows or the controls yet |
| [cellgemma-knockdown-check](https://github.com/di-omics/cellgemma-knockdown-check) | Does a new open model of cell responses beat simple averages on gene knockdowns from a challenge's held-out lists? | A test on 20 K562 knockdowns from the Virtual Cell Challenge's held-out lists, scored against real Perturb-seq data, with its plan and scorer committed before the run; the commits went public with the results. Google's CellGemma (average correlation 0.110 with the real change) scored below both the average shift it ships with (0.152) and the average of 2,128 other knockdowns (0.170), and the right-gene test did not pass. A small proof of concept on a laptop, not a replication of Google's benchmark |
| [retest-or-explore](https://github.com/di-omics/retest-or-explore) | When a reading is surprising, is the next well better spent repeating it or testing a new drug? | A replay of the public PRISM drug screen (1 dose), using the drug and cell line pairs read on all 3 replicate plates; a repeat is a replicate plate from the same compound plate and cell pool, not a fresh sample. On 20 cell lines the coding agent never saw (60 campaigns of 384 wells), where 0 means no better than not screening, never repeating scored 0.150, repeating every reading more than 2 noise SDs from the drug's median in other cell lines 0.154, the agent's first rule 0.200 and its revised rule 0.216; the ceiling is 0.370. Each rule also makes its own predictions there. [RL pilot](https://github.com/di-omics/retest-or-explore#rl-pilot) on 60 more held-out lines, with 1 shared prediction step, so not comparable with the scores before: a 256-parameter policy scored 0.279 untrained, 0.236 after 256 training episodes and 0.305 after 4,096 (mean of 3 seeds), against 0.298 for the fixed rule and 0.316 for the agent's revised rule. [Scaling run](https://github.com/di-omics/retest-or-explore#scaling-rl) on 80 lines never used for testing before, with the same policy design retrained from scratch (4 seeds): 0.299 after 4,096 episodes and 0.305 after 16,384, against 0.282 for never retesting, 0.293 for the fixed rule and 0.313 for the agent's rule. [Where RL loses](https://github.com/di-omics/retest-or-explore#where-rl-loses): a replay on the same 80 lines, designed after seeing those results and with no new training, in which each of a campaign's 4 successive plates of 96 wells is planned by either the 16,384-episode policies or the agent's rule. Although these policies trail the agent's rule most after plate 1, the wells chosen on plates 3 and 4 account for 0.0067 of the final 0.0078 gap, and those on plates 1 and 2 for 0.0011, averaged over every order of handing plates to the agent's rule. 1 agent run on 1 model, and 1 small network design with 3 or 4 seeds: pilots, not a ranking |

</details>

<details>
<summary><b>Biology: reinforcement learning environments</b></summary>

| Project | Question | Result so far |
| --- | --- | --- |
| [drugdev-gym](https://github.com/di-omics/drugdev-gym) | Can the context in bench scientists' heads be captured in a form a model can hill-climb on, with the reward proven true before it is scaled? | v0.1, 10 simulated environments. The reward teaches 30 of 62 scored rule-trap pairs outright and 27 more on average, and is blind to 5. No language-model results are published yet, and nothing has touched hardware, cells, or compounds |
| [longevity-rl](https://github.com/di-omics/longevity-rl) | Does planning improve batch selection? Can a policy tell when simulated aging clocks are misleading? | 2 simulated benchmarks with a hidden truth. So far, 2-round planning finds no more hits than a greedy ranking (41.42 against 42.05 per campaign, over 100 campaigns), and the model-based policy does not beat the scripted reference (0.763 against 0.890 over 16 trials). [Batch results](https://github.com/di-omics/longevity-rl#few-shot-batch-selection) / [Clock results](https://github.com/di-omics/longevity-rl#aging-clock-benchmark) |

</details>

<details>
<summary><b>Lab automation</b></summary>

| Project | Question | Result so far |
| --- | --- | --- |
| [OpenRSI instrument hall](https://github.com/di-omics/autonomous-lab-instruments) | Which software interfaces are documented for each lab instrument, and where does the evidence end? | 775 catalog entries: 286 have a documented device route, 4 a limited readback, 481 are unresolved and 4 have no native interface. Each entry has a simulated twin, from 52 simulation classes. On them, a script that checks every reply solved 18,600 of 18,600 trials, and a single pass without retries 3,100. 287 entries have dedicated code, and all 871 adapter checks passed offline. The [5 workcells](https://di-omics.github.io/autonomous-lab-instruments/functional-units/) are proposed layouts. No hardware runs, and no AI agent has been tested on it |
| [lab-automation-evals](https://github.com/di-omics/lab-automation-evals) | Can an AI agent run lab work, not just analyze the data afterwards? | 9 liquid-handling tasks; in 7 (3 plans, 1 fix to a colleague's plan and the 3 newest) the agent's robot plan runs on a simulated liquid handler and is graded by what ends up in the wells, and in the 3 newest the agent must also add its own QC reads. 100 of 100 scripted controls behave as expected. On the first 6 tasks, 1 run per task by Claude Opus 5.5, blind by instruction only, passed all 6, so those are fair but not yet hard; no agent has run the 3 newest. No person has reviewed the tasks or the keys yet |
| [agentic-lcms-hplc-nmr](https://github.com/di-omics/agentic-lcms-hplc-nmr) | Can an agent ask for LC-MS, HPLC and NMR measurements through the vendor software and get back a result it can trust, without sending instrument parameters? | 1 simulated round ([run page](https://di-omics.github.io/agentic-lcms-hplc-nmr/demo/)): 4 hits start at HPLC purity and the selected ones go on to plasma stability and NMR, with 4 faults planted on purpose (a swapped vial, 2 lost replies, a drifted shim). The swapped vial is not injected, a lost reply is found in the vendor queue so nothing runs twice, a batch that never arrives goes to a person, and the out-of-limit NMR spectrum is not used. 54 tests. Everything is simulated: the vendor call names and XML names are placeholders until bound to the licensed libraries, and nothing has run against real vendor software |
| [plr-lab-world](https://github.com/di-omics/plr-lab-world) | How does software reach each instrument of a lab hall: already decoded in PyLabRobot, through the maker's SDK, or not yet decoded? | 9 simulated stations, 1 example each. All 27 runs (9 stations x 3 cases: clean, lost reply, instrument error) are recorded and [replay step by step](https://di-omics.github.io/plr-lab-world/replay.html). Nothing here ran on a physical instrument, and every volume, position, temperature and timing is a made-up round number |

</details>

<details>
<summary><b>Robotics</b></summary>

| Project | Question | Result so far |
| --- | --- | --- |
| [robot-lab-handling](https://github.com/di-omics/robot-lab-handling) | How far does a general robot model get on everyday lab handling when it is only told what to do? | On 20 matched plate layouts, Astra 6.3 placed 13 plates and Astra 6.2 placed 6, or 13 and 4 when the tray floor also had to carry the plate ([benchmark](https://di-omics.github.io/robot-lab-handling/yam/)). In the first simulated batch, the frozen rules credited Dream-1 with 7 passes across 45 task-layout pairs. 2 of those passes depend on a reading choice ([deviations](https://github.com/di-omics/robot-lab-handling/blob/main/DEVIATIONS.md)): a handover the left hand never made, and a waste-bin pass on a retry after a refused instruction. All 18 layouts for the 6 plate tasks were scored as failures. On the 4 instrument-tending tasks added since, Dream-1 passed 0 of 12. |
| [robot-lab-judge](https://github.com/di-omics/robot-lab-judge) | From camera pictures alone, can a vision model tell whether a robot's lab chore passed? | 475 simulated development scenes of 10 chores. Zero-shot, a small open-weight model says PASS to most scenes, failed or not, and scores about a coin flip (0.47 to 0.51 balanced accuracy). A linear probe, a test of the pictures and not a judge, fitted on scenes from the same simulator, reaches 0.95, so the pictures hold the answer. The probe drops to between 0.70 and 0.81 when the pictures are lightly compressed, shifted by 3 pixels, or both. The sealed test split is unscored |

</details>
