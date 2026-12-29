# The argument behind the work

[Profile](https://github.com/di-omics) / [Projects by theme](PROJECTS.md) / [Results in detail](RESULTS.md)

The long form of what the [profile](https://github.com/di-omics) summarizes. It covers 3 things: what limits how much a lab learns (3 limits), how to tell where 1 experiment loop breaks (4 stages), and what a lab needs, in order of dependence (6 layers).

## The short version

A lab robot can already move liquid. What it does not have is the judgment of the scientist who used to stand at the bench: when a result is real, when a plate should be thrown away, what to run next. That distance, between scientific expertise and robotic execution, is the embodiment gap. My bet is that the instruments already on benches are enough to close it, and that the missing layer is that judgment, written down so that a machine can act on it and be checked against it. Most of what follows is simulated so far; [the last section](#what-is-not-built-yet) lists what has run on real instruments.

Checking is the other half. An AI score in biology is a readout, and I validate it the way a wet lab validates an assay: controls that must separate, traps that must fail, repeats that must agree. [drugdev-gym](https://github.com/di-omics/drugdev-gym) does this for the rewards of 10 simulated drug-development environments, [sc-zprime](https://github.com/di-omics/sc-zprime) for 2 published agent benchmarks in single-cell and spatial biology, and [robot-lab-handling](https://github.com/di-omics/robot-lab-handling) for the scoring of 19 lab tasks for simulated robot arms, with controls and traps so far and repeats still open. The same discipline decides what an autonomous lab can be trusted to do, which is the rest of this page.

## What it is all for

Every layer below exists to serve a single number: **how much a lab learns per dollar per experimental cycle.** Throughput and autonomy only count when they raise that number. A lab that runs 1,000 plates a day and cannot tell which results to believe has bought motion, not information. No repository here measures that number on a real lab yet. The nearest is [plr-minimum-effective](https://github.com/di-omics/plr-minimum-effective), a simulated search for the sequencing prep with the most unique reads per dollar.

3 things cap that number, and they are not the ones usually shopped for.

**The ceiling is set by design, not by spend.** Some questions cannot be answered at any budget, because the experiment threw the information away. Pool 96 wells before each one gets its own index tag, and no amount of sequencing recovers which cell produced which molecule. In the same way, if no quality check in a cycle can be evaluated, the cycle yields data and no decision. Separating "buy more" from "this cannot work" is the most useful thing a lab can compute before it spends.

**The discount nobody applies is silent failure.** A campaign with destructive failure modes that nothing would catch does not yield its nominal information. Some fraction of its output is confidently wrong, and confidently wrong is worse than missing, because it gets acted on. The clearest case here is simulated, with a fixed script in charge and no language model. In [plr-lab-world](https://github.com/di-omics/plr-lab-world/tree/main/loop), 1 pipetting channel that delivers 40% too little leaves the replicates, the Z-prime quality score (how well a plate separates the full effect from none) and the plate's 2 controls looking fine, and the loop's small statistical model misjudges at least 1 compound family in 100 of 100 runs. With a dye check on each liquid handler it is 6 of 100, about the same as when nothing is wrong.

**The binding constraint is usually not the one being priced.** A lab is held back by whichever of these is weakest: execution, measurement, failure detection, the record, instrument upkeep or expert transfer. Money spent on a stronger one does not lift the weakest. [autonomous-lab](https://github.com/di-omics/autonomous-lab) checks the first 4 for a protocol and names which break. It does not put a dollar figure on any of them. 1 case it works through: on its single-cell genomics reference protocol, even with every instrument command decoded, which sample a result came from would still be unproven, because a person carries the plate between instruments 5 times and nothing observes it. More decoding cannot close those 5 gaps. Barcodes read at both ends can.

That last point is why the work here is built the way it is. **Orchestration is buildable.** Scheduling instruments, moving plates, tracking samples, and holding provenance are engineering with known shapes, and the code here models them. What is genuinely scarce, and therefore what is worth paying for, is **laboratory intelligence**: knowing what a result means, what to run next, when a clean-looking plate should be thrown away, and what a robot must prove before it is trusted with the step. That is the part that does not come in a box.

## The bet

Autonomous labs are not waiting on a vendor to ship AI-native instruments. My bet is that the instruments already on benches are enough. [plr-reverse-engineer](https://github.com/di-omics/plr-reverse-engineer) is how I test that, with playbooks for 5 instruments that have no published automation API. None of their command sets is decoded yet, so the bet is still open. A wider survey shows how far there is to go: in the [OpenRSI instrument hall](https://github.com/di-omics/autonomous-lab-instruments), 286 of 775 catalog entries have a device route documented in a cited source, which is a route on paper and not a tested connection, and 481 are unresolved.

What is actually missing is the layer above the hardware: **a way to encode a domain expert's judgment into autonomous execution, and to have that expert orchestrate the automation rather than operate it.**

That layer is the hard part, and it is hard for a specific reason. A written protocol is not what an experienced scientist does; it is the subset that survived being written down. The rest (when a result is real, when a sample is still recoverable, when a clean-looking plate should be thrown away) lives in 1 person's head, gets applied many times a week, and is exactly what fails to transfer when a lab automates. Buying a better robot does not touch it.

So the work is built around making that judgment explicit, attributable, and checkable: thresholds that carry the basis they rest on, gates that refuse to fire when their input is untrustworthy, failure modes that declare how they would be caught and get downgraded when that path does not exist, and benchmarks a robot must meet before it is trusted with a task. An operation nobody has benchmarked is untrusted by default.

The smallest working piece of that layer here is in [plr-mcp](https://github.com/di-omics/plr-mcp). 1 of its 16 tools applies a scientist's written rule for when a dose-response curve needs a second plate and puts each call in the run record. The rule is scored on simulated screens. Plain code applies it today; no AI agent has been tested with it.

## 4 stages, not 1 number

Executing a protocol is the stage everyone measures. A lab that executes perfectly and cannot tell a good plate from a bad one is not running an experiment, it is moving liquid. Closing a single loop takes 4 things, and they fail independently:

| Stage | The question | What a failure calls for |
| --- | --- | --- |
| **Execute** | can the machine perform the step? | decoding the instrument's commands |
| **Measure** | does a result arrive, from the right assay? | an instrument that returns a usable number |
| **Decide** | would anything notice when it goes wrong? | a way to detect the failures that destroy material |
| **Record** | could it be proven and replayed afterwards? | barcodes, or an arm that reports its moves |

On the single-cell genomics reference protocol, all 4 currently break, for 4 different reasons, and an unattended run would reach step 1 of 18 before it stops. Collapsing that into a single autonomy percentage would hide which budget to spend. [autonomous-lab](https://github.com/di-omics/autonomous-lab) computes it with `autonomous-lab loop single_cell_genomics`.

## The stack: 6 layers

An autonomous lab is not a single machine, and the pieces fail independently. This is the order they depend on each other, because each one is what makes the next one meaningful. The repositories here do not wait for that order: they work on several layers at once, mostly in simulation.

The [Lab automation](RESULTS.md#lab-automation) results walk the repos in 5 steps. This is the longer list of what a lab needs, whether or not a repo here covers it yet.

| Layer | Nearest work here | Status today |
| --- | --- | --- |
| 1 / Move it | [autonomous-lab](https://github.com/di-omics/autonomous-lab), the hall's assay simulations, [robot-lab-handling](https://github.com/di-omics/robot-lab-handling) | computed for the single-cell genomics reference protocol, and simulated |
| 2 / See it | `autonomous-lab vision`, [robot-lab-judge](https://github.com/di-omics/robot-lab-judge) | a written classification, and simulated scenes |
| 3 / Gate | the dye check in [plr-lab-world](https://github.com/di-omics/plr-lab-world/tree/main/loop) | simulated |
| 4 / Close the loop | the cell-assay loop in [plr-lab-world](https://github.com/di-omics/plr-lab-world/tree/main/loop) | simulated |
| 5 / Keep it running | a dye-check certificate that expires, in the same loop | simulated; no model of wear or scheduled service |
| 6 / Intelligence | [plr-mcp](https://github.com/di-omics/plr-mcp), [star-assay-bench](https://github.com/di-omics/star-assay-bench), [retest-or-explore](https://github.com/di-omics/retest-or-explore) | 2 simulated, 1 a replay of a real public screen |

**1 / Move it.** Multi-instrument orchestration and the arm that carries plates between boxes. Running 1 plate at a time wastes the instruments, so the moment a second enters, a set of constraints appears that no single-run report can see: 2 plates want the same liquid handler, a human is needed at 2am, a finished plate sits on a deck nobody can clear. With plates in flight, the busiest instrument sets the cycle time, and `autonomous-lab throughput single_cell_genomics` will not quote plates per day until every step has been timed. The arm can be priced the same way: on the same protocol, `autonomous-lab ledger single_cell_genomics` finds **5 plate hops that only a plate mover removes, and 8 steps blocked on undecoded commands that no arm helps.** Which purchase helps is computable before the order rather than after it.

2 simulations show this layer in motion. [4 assay simulations](https://di-omics.github.io/autonomous-lab-instruments/functional-units/workflow/?workflow=ipone) in the OpenRSI hall each follow up to 4 plates from instrument to instrument and show what happens when a reader is busy; the clock, the replies and the signals are made up, and no physical equipment runs. And [robot-lab-handling](https://github.com/di-omics/robot-lab-handling) has 2 AI models place plates at a station of 2 simulated arms on the same 20 layouts: 13 placed against 6, with 1 attempt per layout, so repeatability is open.

**2 / See it, and know what seeing cannot do.** Deploy the best available vision, and be precise about its ceiling. `autonomous-lab vision` sorts conditions into `visible`, `visible_indirect`, and `invisible`, and that last boundary is a claim about **physics, not model quality**. No amount of training data separates a well of active enzyme from one of denatured enzyme, because the photons are identical. [robot-lab-judge](https://github.com/di-omics/robot-lab-judge) tests the model side: on 475 simulated development scenes of 10 tasks, a small open-weight vision model asked for pass or fail with no training scores about a coin flip (0.47 to 0.51 balanced accuracy). Nothing has been scored on its sealed test split, and no person has reviewed the code or the numbers yet.

**3 / Gate what vision cannot reach.** This is the composition that makes the whole thing work, and it is why seeing and gating are planned together. Where a camera physically cannot see the failure, an assay is the *only* remaining option: a plate read, a bioanalyzer trace, a quantification step. So an invisible failure with no gate behind it is uncovered, and no computer-vision budget will ever change that. Deploying a newer model has a ceiling, and the ceiling is computable in advance. The dye check above is a gate of this kind.

**4 / Close the loop.** Measure, compare, correct. Each of those has a specific way of being fake, and the load-bearing one is latency: a measurement taken after the material is consumed cannot steer anything however accurate it is. It is a post-mortem, not a control loop.

**5 / Keep it running.** Instruments wear, calibrations expire, consumables deplete. A schedule that ignores this is a schedule for the first week. The insurance question is not "when will it fail" (predicting that needs reliability data nobody here has) but *what is this instrument currently entitled to be trusted with*, and does a planned campaign cross a service boundary mid-run. Nothing downstream repairs a plate that started before a calibration expired and finished after. No repository here models wear or scheduled service yet. The nearest to an expiring calibration is in the simulated [plr-lab-world](https://github.com/di-omics/plr-lab-world/tree/main/loop) loop: a liquid handler's dye-check certificate lasts 3 assay plates and ends early when the handler is serviced.

**6 / Then the intelligence layer.** Once the infrastructure holds, the thing that is actually missing is the transfer itself: **a scientist demonstrating an operation, and a machine measured against that demonstration.** That is the step between "the robot executes the script" and "the robot performs the task as well as the person who taught it."

3 benches here score 1 judgment call each: when a dose-response curve needs a second plate ([plr-mcp](https://github.com/di-omics/plr-mcp), simulated), whether to repeat a suspect well or measure a new one ([star-assay-bench](https://github.com/di-omics/star-assay-bench), simulated), and whether to repeat a surprising reading or test a new drug ([retest-or-explore](https://github.com/di-omics/retest-or-explore), a replay of a public screen). No AI agent run is reported for the first 2 yet.

An expert demonstration is *data, not authority*. A scientist doing something twice is not a specification: it is 2 observations with a spread, and the spread is the information. Most operations have no expert envelope at all, and that list is the real backlog of an automation programme. Nobody writes it down. `autonomous-lab knowledge` is a first step: today it holds 8 written expert judgments, 4 of them marked as backed by in-house data that is not in the repository, and 7 robot benchmarks: 2 met, 1 failed and 4 not measured yet. It does not hold demonstrations yet.

## What is not built yet

The intelligence layer is the newest and least proven part of the stack, and most of it is simulated. On real instruments, what has run so far is 11 supervised operations with no liquid, the deck movements of 1 sequencing preparation, a tip pickup, and 9 dye and water runs on an Opentrons Flex, 6 of which finished, with nothing read out: see [what ran where](RESULTS.md#what-ran-where). There is no sustained production evidence here and no wet biological endpoint yet.
