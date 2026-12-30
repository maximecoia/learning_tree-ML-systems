<div align="center">

# ML Systems

**From a blank file to a contribution in an inference engine.**<br>
The public trace of a roadmap toward ML systems, kept as the work happens.

<img src="https://skillicons.dev/icons?i=py,pytorch,c,linux,docker,kubernetes,prometheus,git,githubactions" alt="Python, PyTorch, C, Linux, Docker, Kubernetes, Prometheus, Git and GitHub Actions"><br>
<sub>in use now</sub>

`bases` → `inference` → `infrastructure` → `contribution` → `service` → `CPU` → `profiling` → `kernel` → `CUDA` → `scale`

</div>

---

## Start here

| Project | What it shows |
|---|---|
| **[A model server on Kubernetes, broken on purpose](ms-04-infrastructure/ops-01-operations/README.md)** | llama-server read by Prometheus, with its only pod deleted under load. Clients lost 8 requests in 6 seconds, then 1 and 3 with two replicas. [The post-mortem](ms-04-infrastructure/ops-01-operations/ex01/incident/postmortem.md) |
| **[A GPT trained on Jules Verne](ms-00-foundations/l1-01-gpt-corpus)** | 164,065 parameters, attention written by hand, dev loss 1.7480 against 2.3928 for a counted bigram. Data, configuration and weights are published |
| **[Born2beroot](ms-02-python-sysadmin/sh-01-b2br)** | A Debian server installed by hand: encrypted partitions, a firewall, a strict sudo and password policy, and a monitoring script |

## What this is

ML systems is the part of machine learning that takes the model as given and
asks how to run it. What does it cost? Where does the time go? What saturates
first? What does a change actually buy? An inference server, a scheduler, a
cache or a kernel decides whether a model is usable at all.

This repository is the public trace of a roadmap toward that field. The roadmap
runs alongside the common core of the 42 school. It has twelve
phases, numbered 0 to 11 like their folders, from the bases before the school
to inference across several GPUs. Each phase names a competence; an internship
or a first job follows from them and is not a phase. It aims at three results a reader can
check from outside:

1. the saturation curve of an unknown inference server, produced in half a day;
2. an inference server, llama-server, deployed on Kubernetes, its metrics in
   Prometheus, an outage written up, and its curve replayed under load;
3. a pull request in the vLLM organisation, whose review a maintainer takes up.

The CUDA kernel that beats a reference comes after the common core, once a GPU
is in reach.

Only work that survives being read by someone else lands here: code that runs,
checks that can fail, and a write-up of what each decision cost.

A few words recur on this page:

- **The imposed layer** is the 42 common core: the school's projects, graded by
  peers and validated on the school's intranet, the *intra*. The school groups
  them into numbered *milestones*.
- **The added layer** is everything I add on top: measurement, inference,
  infrastructure, kernels. It is what the school does not teach.
- **L1 to L5** are the five public deliverables of the added layer, one object
  each: L1 a GPT trained by hand, L2 the throughput and latency curve of an
  inference server, L3 a pull request in the vLLM organisation, L4 a GPU
  profile, L5 a CUDA kernel that beats a reference.
- **The prep** is phase 0, the work done before the school started.

## Where the work stands

<!-- compteurs: written by carte_phases.py from the graders. Do not edit by hand. -->
Phase 4, [`ms-04-infrastructure`](ms-04-infrastructure), is the one in progress: **2 of 16 graded exercises** pass. It is paced by school milestone 5; [`ms-00-foundations`](ms-00-foundations) closed on 2 October 2026. Every number in this section is read from a grader by `carte_phases.py`, except that an exercise of a school project counts only once the school validates the project, and [the phase page](ms-04-infrastructure/README.md#what-to-do-in-order) lists the work in order with the next step marked.

| Track | State | |
|---|---|---|
| The front door, inference on Kubernetes | 2 of 7 exercises | [the phase page](ms-04-infrastructure/README.md#what-to-do-in-order) |
| The school's milestone 5 | 0 of 3 projects validated by the school · 0 of 4 exercises done ahead, kept out of this repository | [below](#the-42-common-core) |
| Tests and CI | not started · graded by GitHub Actions, green or red on every push | [the phase page](ms-04-infrastructure/README.md#what-to-do-in-order) |
| Linux systems | not started · graded by `./corriger`, in a real Linux, and SadServers | [the phase page](ms-04-infrastructure/README.md#what-to-do-in-order) |
| Go | 0 of 5 exercises | [the phase page](ms-04-infrastructure/README.md#what-to-do-in-order) |
| Distributed systems | not started · graded by the course's own tests, under `go test -race` | [the phase page](ms-04-infrastructure/README.md#what-to-do-in-order) |
| The control layer, paused | paused until the common core ends | [the phase page](ms-04-infrastructure/README.md#what-to-do-in-order) |
| Interviews, in the background | not started · graded by LeetCode's judge, on cases nobody sees | [the phase page](ms-04-infrastructure/README.md#what-to-do-in-order) |
<!-- /compteurs -->

## The roadmap

<!-- avancement: written by carte_phases.py from the graders. Do not edit by hand. -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/roadmap-dark.svg">
  <img src="assets/roadmap-light.svg" width="100%" alt="The roadmap: ms-00-foundations, closed on 2 Oct 2026; ms-01-c-core, milestones 1 to 3; ms-02-python-sysadmin, milestone 4; ms-03-inference-basics, Maxime, L2 after the first applications; ms-04-infrastructure, 2 of 16 exercises; ms-05-contribution, milestone 6; ms-06-service, milestones 7 and 8; ms-07-cpu, after the core; ms-08-profiling, after the core; ms-09-kernel, after the core; ms-10-cuda, after the core; ms-11-scale, after the core.">
</picture>
<!-- /avancement -->

| Phase | Paced by | What it buys | Sub-modules |
|---|---|---|---|
| [`ms-00-foundations`](ms-00-foundations)<br>the bases, Python and maths | before the school | enter the school with a GPT trained by hand | 8 |
| [`ms-01-c-core`](ms-01-c-core)<br>the graded C of the common core | school milestones 1 to 3 | libft, ft_printf, get_next_line and push_swap, ticked here once the school's intra validates them | 4 |
| [`ms-02-python-sysadmin`](ms-02-python-sysadmin)<br>Python, administration, network | school milestone 4 | the Python piscine, Born2beroot and NetPractice, ticked here once the school's intra validates them | 3 |
| [`ms-03-inference-basics`](ms-03-inference-basics)<br>measured inference, the basics | Maxime, L2 after the first applications | the saturation curve of an unknown inference server produced in half a day | 11 |
| **[`ms-04-infrastructure`](ms-04-infrastructure)**<br>school and the front door | school milestone 5 | llama-server on Kubernetes with its metrics in Prometheus and an outage written up, before milestone 5 opens; then tests and CI, Linux systems, milestone 5, the Inception stack ported to Kubernetes, Go, then MapReduce and a key/value server from MIT 6.5840, with interview practice alongside; the inference control layer paused until the common core ends | 10 |
| [`ms-05-contribution`](ms-05-contribution)<br>the school's AI projects, entering vLLM | school milestone 6 | milestone 6, starvation measured in Codexion under FIFO and EDF, a first pull request in AIBrix, the vLLM organisation's Kubernetes control plane | 12 |
| [`ms-06-service`](ms-06-service)<br>agents, network, the service | school milestones 7 and 8 | milestones 7 and 8, with the cost per million tokens of every model in Agent Smith's report, a Kubernetes controller in Go paused until the common core ends, then transcendence, crossed fast, taking its serving and monitoring part, and ft_resume | 6 |
| [`ms-07-cpu`](ms-07-cpu)<br>the C engine, parallelism on CPU | after the common core | the school's specialisation, the inference engine in C, the C++ modules up to vectors, then a thread pool, the cost of a lock, SIMD lanes and a task scheduler, measured | 11 |
| [`ms-08-profiling`](ms-08-profiling)<br>profiling, predict then measure | after the common core | the regime of a workload predicted before it is measured, an unknown Nsight timeline read in ten minutes, the L4 profile, a GPU MODE ranking and the rest of the C++ modules | 11 |
| [`ms-09-kernel`](ms-09-kernel)<br>the first kernel, in CUDA and Triton | after the common core | from philosophers to warps, the first CUDA kernels and their divergence, then Triton from vector addition to matmul, with a written measurement note | 6 |
| [`ms-10-cuda`](ms-10-cuda)<br>CUDA down to the assembly | after the common core | CUDA from indexing and coalescing through tiling, reduction, occupancy and the roofline down to SASS, then the kernel that beats the reference, and minishell | 10 |
| [`ms-11-scale`](ms-11-scale)<br>precision, several GPUs, evaluation | after the common core | numerical precision measured, several GPUs, data and evaluation, modern C++, and CS336's systems assignment | 5 |

**No estimated dates.** Two dates on this page are facts: the prep closed on
2 October 2026, and the school started on 9 November 2026. The rest is paced,
not scheduled. The added layer moves at its own speed: the prep closed four
weeks early, and the 40 measurement and inference exercises of phase 3 were
done before the school opened. The imposed layer moves with the school's
milestones. So a phase opens on its prerequisites rather than on a date: the
order is fixed and the pace is not. The reasons are in
[`DECISIONS.md`](DECISIONS.md#why-the-roadmap-has-no-dates).

Each phase has its own page, generated from the curriculum, with its
sub-modules in the order of the work and the state of each.

## The 42 common core

The school's projects are the imposed layer of the roadmap. A project's code
comes here only once the school validates it, as handed in, for the reason
given [below](#what-is-not-here). This is where each one sits.

<!-- ecole: written by carte_phases.py from the school's grades. Do not edit by hand. -->
| Milestone | Phase | Projects |
|---|---|---|
| 1 to 3 | [`ms-01-c-core`](ms-01-c-core) | <img src="assets/badges/42/libfte.png" width="80" alt="libft, validated" title="libft, validated"> <img src="assets/badges/42/ft_printfe.png" width="80" alt="ft_printf, validated" title="ft_printf, validated"> <img src="assets/badges/42/get_next_linee.png" width="80" alt="get_next_line, validated" title="get_next_line, validated"> <img src="assets/badges/42/push_swape.png" width="80" alt="push_swap, validated" title="push_swap, validated"> |
| 4 | [`ms-02-python-sysadmin`](ms-02-python-sysadmin) | <img src="assets/badges/python_piscine-locked.svg" width="80" alt="Python piscine, not yet validated" title="Python piscine, not yet validated"> <img src="assets/badges/42/born2beroote.png" width="80" alt="Born2beroot, validated" title="Born2beroot, validated"> <img src="assets/badges/42/netpracticee.png" width="80" alt="NetPractice, validated" title="NetPractice, validated"> |
| 5 | [`ms-04-infrastructure`](ms-04-infrastructure) | <img src="assets/badges/a_maze_ing-locked.svg" width="80" alt="A-Maze-ing, not yet validated" title="A-Maze-ing, not yet validated"> <img src="assets/badges/pac_man-locked.svg" width="80" alt="Pac Man, not yet validated" title="Pac Man, not yet validated"> <img src="assets/badges/42/inceptione-locked.svg" width="80" alt="Inception, not yet validated" title="Inception, not yet validated"> |
| 6 | [`ms-05-contribution`](ms-05-contribution) | <img src="assets/badges/call_me_maybe-locked.svg" width="80" alt="Call Me Maybe, not yet validated" title="Call Me Maybe, not yet validated"> <img src="assets/badges/rag_against_the_machine-locked.svg" width="80" alt="RAG against the machine, not yet validated" title="RAG against the machine, not yet validated"> <img src="assets/badges/codexion-locked.svg" width="80" alt="Codexion, not yet validated" title="Codexion, not yet validated"> |
| 7 and 8 | [`ms-06-service`](ms-06-service) | <img src="assets/badges/fly_in-locked.svg" width="80" alt="Fly-in, not yet validated" title="Fly-in, not yet validated"> <img src="assets/badges/agent_smith-locked.svg" width="80" alt="Agent Smith, not yet validated" title="Agent Smith, not yet validated"> <img src="assets/badges/the_answer_protocol-locked.svg" width="80" alt="The Answer Protocol, not yet validated" title="The Answer Protocol, not yet validated"> <img src="assets/badges/42/ft_transcendencee-locked.svg" width="80" alt="ft_transcendence, not yet validated" title="ft_transcendence, not yet validated"> <img src="assets/badges/ft_resume-locked.svg" width="80" alt="ft_resume, not yet validated" title="ft_resume, not yet validated"> |
| after the core | [`ms-07-cpu`](ms-07-cpu) | <img src="assets/badges/42/cppe-locked.svg" width="80" alt="C++ modules, not yet validated" title="C++ modules, not yet validated"><br>after the school's specialisation |
| after the core | [`ms-10-cuda`](ms-10-cuda) | <img src="assets/badges/42/minishelle-locked.svg" width="80" alt="minishell, not yet validated" title="minishell, not yet validated"><br>after the school's specialisation |
<!-- /ecole -->

A badge turns to colour when the school validates the project, and stays grey
until then. Work done ahead does not count: the school grades from 9 November
2026. The Python piscine has eleven modules and its badge waits for all of
them, but each module comes here as soon as it is validated, as
[phase 2](#phase-2-python-administration-network) describes. The badges come from
[ayogun/42-project-badges](https://github.com/ayogun/42-project-badges), drawn
for 42 São Paulo, and are kept in [`assets/badges/42`](assets/badges/42) under
their MIT licence. That collection predates the 2026 common core, so its ten
new projects have no badge there. Theirs are home-made, in the same shape, by
[`assets/badges/draw.py`](assets/badges/draw.py).

## The roadmap's own modules

The added layer and its proofs get one badge per module, in the same shape. A
badge turns to colour when every sub-module of its module passes its graders,
or when a person has validated it, and it stays grey until then. Violet frames
the added layer, gold a deliverable or a proof. The libft, C++ and minishell
modules carry their school badge above instead.

<!-- badges: written by carte_phases.py from the graders. Do not edit by hand. -->
| Phase | Modules |
|---|---|
| [Phase&nbsp;0](ms-00-foundations) | <img src="assets/badges/roadmap/py-foundations.svg" width="72" alt="PYTHON FOUNDATION, earned" title="PYTHON FOUNDATION, earned"> <img src="assets/badges/roadmap/ms-maths.svg" width="72" alt="MATHS, earned" title="MATHS, earned"> <img src="assets/badges/roadmap/rte-route-l1.svg" width="72" alt="ROUTE TO L1, earned" title="ROUTE TO L1, earned"> <img src="assets/badges/roadmap/l1-deliverable.svg" width="72" alt="L1 · A GPT, earned" title="L1 · A GPT, earned"> |
| [Phase&nbsp;3](ms-03-inference-basics) | <img src="assets/badges/roadmap/mes-performance.svg" width="72" alt="MEASUREMENT, earned" title="MEASUREMENT, earned"> <img src="assets/badges/roadmap/inf-measure.svg" width="72" alt="INFERENCE, earned" title="INFERENCE, earned"> <img src="assets/badges/roadmap/l2-deliverable-locked.svg" width="72" alt="L2 · THE CURVE, not yet" title="L2 · THE CURVE, not yet"> |
| [Phase&nbsp;4](ms-04-infrastructure) | <img src="assets/badges/roadmap/go-basics-locked.svg" width="72" alt="GO, not yet" title="GO, not yet"> <img src="assets/badges/roadmap/ops-operations-locked.svg" width="72" alt="KUBERNETES, not yet" title="KUBERNETES, not yet"> <img src="assets/badges/roadmap/ci-tests-locked.svg" width="72" alt="TESTS · CI, not yet" title="TESTS · CI, not yet"> <img src="assets/badges/roadmap/lnx-systems-locked.svg" width="72" alt="LINUX, not yet" title="LINUX, not yet"> <img src="assets/badges/roadmap/ds-intro-locked.svg" width="72" alt="DISTRIBUTED, not yet" title="DISTRIBUTED, not yet"> <img src="assets/badges/roadmap/ops-control-locked.svg" width="72" alt="CONTROL LAYER, not yet" title="CONTROL LAYER, not yet"> <img src="assets/badges/roadmap/pro-interviews-locked.svg" width="72" alt="INTERVIEWS, not yet" title="INTERVIEWS, not yet"> |
| [Phase&nbsp;5](ms-05-contribution) | <img src="assets/badges/roadmap/inf-speculative-locked.svg" width="72" alt="SPECULATIVE, not yet" title="SPECULATIVE, not yet"> <img src="assets/badges/roadmap/inf-memory-locked.svg" width="72" alt="MEMORY, not yet" title="MEMORY, not yet"> <img src="assets/badges/roadmap/inf-vllm-locked.svg" width="72" alt="VLLM, not yet" title="VLLM, not yet"> <img src="assets/badges/roadmap/l3-deliverable-locked.svg" width="72" alt="L3 · CONTRIB, not yet" title="L3 · CONTRIB, not yet"> |
| [Phase&nbsp;6](ms-06-service) | <img src="assets/badges/roadmap/go-controller-locked.svg" width="72" alt="GO CONTROLLER, not yet" title="GO CONTROLLER, not yet"> |
| [Phase&nbsp;7](ms-07-cpu) | <img src="assets/badges/roadmap/c-inference-engine-locked.svg" width="72" alt="C ENGINE, not yet" title="C ENGINE, not yet"> <img src="assets/badges/roadmap/c-concurrency-locked.svg" width="72" alt="CONCURRENCY, not yet" title="CONCURRENCY, not yet"> <img src="assets/badges/roadmap/cs149-cpu-locked.svg" width="72" alt="CS149 · CPU, not yet" title="CS149 · CPU, not yet"> |
| [Phase&nbsp;8](ms-08-profiling) | <img src="assets/badges/roadmap/par-profiling-locked.svg" width="72" alt="PROFILING, not yet" title="PROFILING, not yet"> <img src="assets/badges/roadmap/l4-deliverable-locked.svg" width="72" alt="L4 · PROFILE, not yet" title="L4 · PROFILE, not yet"> <img src="assets/badges/roadmap/gpu-competition-locked.svg" width="72" alt="GPU MODE, not yet" title="GPU MODE, not yet"> |
| [Phase&nbsp;9](ms-09-kernel) | <img src="assets/badges/roadmap/cs149-gpu-locked.svg" width="72" alt="CS149 · GPU, not yet" title="CS149 · GPU, not yet"> <img src="assets/badges/roadmap/tri-triton-locked.svg" width="72" alt="TRITON, not yet" title="TRITON, not yet"> |
| [Phase&nbsp;10](ms-10-cuda) | <img src="assets/badges/roadmap/cu-cuda-locked.svg" width="72" alt="CUDA, not yet" title="CUDA, not yet"> <img src="assets/badges/roadmap/l5-deliverable-locked.svg" width="72" alt="L5 · KERNEL, not yet" title="L5 · KERNEL, not yet"> |
| [Phase&nbsp;11](ms-11-scale) | <img src="assets/badges/roadmap/num-precision-locked.svg" width="72" alt="PRECISION, not yet" title="PRECISION, not yet"> <img src="assets/badges/roadmap/dist-multigpu-locked.svg" width="72" alt="MULTI-GPU, not yet" title="MULTI-GPU, not yet"> <img src="assets/badges/roadmap/cpp-modern-locked.svg" width="72" alt="MODERN C++, not yet" title="MODERN C++, not yet"> <img src="assets/badges/roadmap/qua-evaluation-locked.svg" width="72" alt="EVALUATION, not yet" title="EVALUATION, not yet"> |
<!-- /badges -->

## Phase by phase

Each phase ends on a test named in advance. This is what each one holds so
far and what still closes it. Every phase page lists its work in order, with
the state of each step read from its grader.

### Phase 0, the bases: a GPT trained by hand

**Closed on 2 October 2026.**

- **[The Python foundation](PYTHON.md)**: 26 exercises in three modules, from
  input you do not control to a command installed on the PATH.
- **[The maths](MATHS.md)**: 20 exercises in plain Python, from linear algebra
  to statistics that count their own error rate.
- **[L1, a GPT trained on Jules Verne](ms-00-foundations/l1-01-gpt-corpus)**:
  written from a blank file in `torch`, attention by hand, 164,065 parameters
  trained in 69 seconds on a laptop CPU. Dev loss 1.7480, against 2.3928 for
  a counted bigram. Weights in
  [a release](https://github.com/maximecoia/learning_tree-ML-systems/releases/tag/l1-01-gpt-corpus-v1).

The route to L1 borrows every step:
[Sasha Rush's Tensor Puzzles](ms-00-foundations/rte-01-puzzles), graded by
their own checker, then chapters 2 to 5 of Raschka's book in
[`rte-route-l1`](ms-00-foundations/rte-route-l1), graded by tests written
against what each chapter states and broken on purpose first
([why](DECISIONS.md#borrowed-graders-not-written-lessons)).

#### The acceptance test

[`verifier.py`](ms-00-foundations/l1-01-gpt-corpus/verifier.py) was written
before the model. It reads tensors, never the architecture, and publishes
what breaking each check costs on a reference implementation.

| Gate | What has to land |
|---|---|
| 1 | logits of shape `(B,T,V)`, and no loss without a target |
| 2 | a loss at initialisation close to `ln(V)` |
| 3 | drift **exactly 0.0** when future tokens change |
| 4 | a task that only position can solve |
| 5 | 32 fixed sequences overfitted in 400 steps |
| 6 | `generate` past the block size |
| 7 | trained weights 0.10 below a counted bigram on dev |

Gate 7 grades the training: without it, a model never trained passes the
other six.

#### What closes L1

Two parts. `gpt.py` passing the seven gates, graded by a terminal, closed the
phase. The public write-up, graded by a person, completes L1: someone else
must replay it without asking a question, from the corpus and its
preparation script, the seeded run, the loss curves, unsorted samples, and
every number beside a baseline. L1 was published on 1 October 2026 and
validated the next day.

### Phase 1, the graded C of the common core

**Done.** The school validated all four projects, the first three at defense:
libft on 15 November 2026, ft_printf and get_next_line on 18 November, and
push_swap on 25 November. They come in as handed in.

- **[libft](ms-01-c-core/c-01-libft)**: a C library rewritten from scratch,
  that later projects reuse instead of the standard library. Pointers,
  strings, allocation and its failure paths, linked lists.
- **[ft_printf](ms-01-c-core/c-02-printf)**: `printf` rebuilt on `write`
  alone, with variadic arguments, matching the system's output byte for byte.
- **[get_next_line](ms-01-c-core/c-03-gnl)**: one line of a file descriptor
  per call, with a buffer kept between calls, on files, pipes and the
  standard input.
- **[push_swap](ms-01-c-core/c-04-pushswap)**: sorting with two stacks and
  eleven operations, in as few moves as possible. Three algorithms of three
  complexity classes, and an adaptive mode that measures the disorder first.

### Phase 2, Python, administration, network

**In progress.** Born2beroot and NetPractice were validated on 11 December
2026. What is left is the Python piscine.

- **[The Python piscine](ms-02-python-sysadmin/t42-01-piscine-python)**:
  eleven modules, from functions to validated models. L2 and the tests of
  phase 4 are written in Python. Each module comes here
  once validated, with a README that explains its notions and its exercises.
- **[Born2beroot](ms-02-python-sysadmin/sh-01-b2br)**: a Debian server
  installed by hand in a virtual machine, with encrypted partitions, a
  firewall, a strict sudo and password policy, and a monitoring script.
- **[NetPractice](ms-02-python-sysadmin/sh-02-netpractice)**: ten levels of
  IP addressing and routing solved without tools.

### Phase 3, measured inference, the basics

**Exercises done, L2 waiting.** Its forty exercises pass their graders, as
[its page](ms-03-inference-basics/README.md#what-to-do-in-order) shows. What is
left is L2, which comes after the first applications.

- **[Measurement](ms-03-inference-basics/README.md#what-to-do-in-order)**: a
  stopwatch that ignores warm-up and noise, orders of magnitude estimated
  before any code, and a profiler that finds the costly function and proves
  the fix.
- **[Measured inference](ms-03-inference-basics/README.md#what-to-do-in-order)**:
  an inference server queried under a written protocol, prefill and decode
  told apart, Llama's RMSNorm, SwiGLU and RoPE through CS336's public tests,
  the KV cache and quantization put in numbers, then a load harness and the
  point where a served model breaks.
- **L2, the curve**, still to come: the throughput and latency of an unknown
  inference server, published with its protocol, its breaking point and the
  physical limit that sets it. A reader grades it, not a terminal. It waits
  for the first applications.

### Phase 4, the school and the front door

**In progress**, and the counters above follow it. The added work opens
before the school's milestone 5, and
[the phase page](ms-04-infrastructure/README.md#what-to-do-in-order) lists it
in the order it is done.

- **[The front door](ms-04-infrastructure/README.md#what-to-do-in-order)**:
  [the server and its outage](ms-04-infrastructure/ops-01-operations/README.md) are done: llama-server
  on a local Kubernetes with its metrics in Prometheus, then an outage caused
  on purpose, its alert and its blameless post-mortem. Still to come: the
  Inception stack ported to the cluster, the curve replayed, and Helm,
  Terraform, a CI and a managed cloud.
- **Tests and CI**, then **Linux systems**: a pytest suite on push_swap run
  by GitHub Actions, then processes, signals, `/proc`, a TCP server with
  `poll`, and broken servers repaired on SadServers.
- **The school's milestone 5**: A-Maze-ing, Pac Man and Inception.
- **Go**, before The Answer Protocol, then **distributed systems**: MIT
  6.5840's MapReduce and key/value server, graded by the course's own tests.
  **Interviews** run in the background.
- **The control layer** keeps its place and is paused until the common core
  ends.

### Phases 5 to 11

**Not started**, except the first exercise of phase 7's
[inference engine in C](ms-07-cpu/c-06-engine), its model loader, written
ahead. Phases 5 and 6 follow the school's milestones 6 to 8, each with work
grafted onto a project: a first pull request in the vLLM organisation, the
cost per million tokens in Agent Smith's report. Phase 6's Go controller is
paused until the common core ends. Phases 7 to 11 come after the common core:
the CPU, profiling, the first kernels, CUDA down to the assembly, then several
GPUs. The [roadmap table](#the-roadmap) says what each one buys.

## How it is built

- **The school comes first, and the rest is grafted onto it.** The 42 common
  core is the imposed layer. It buys the title and the time. The added layer
  is what produces anything rare, and it is what this repository holds. During
  the common core, an added module enters only when it is cheaper done together
  with a school project, when its delay could not be caught up later, or when
  a job posting I aim at names it in writing
  ([why](DECISIONS.md#applying-during-the-core-and-what-moved-ahead)).
  Everything else waits for the end of the core. A phase counts as done on its
  school milestones and their grafts.
- **A phase ends on a binary test, named in advance.** Not on a feeling, and
  not on a date. Phase 0 closed on 2 October 2026, when `gpt.py`, written from
  a blank file, passed the seven gates of [its acceptance test](#the-acceptance-test).
- **Nothing is graded by its own author alone.** Every step of the route is
  borrowed from existing work. The first ships its own grader. The chapters
  after it are graded by tests written against what each chapter states. All
  of them lead to an acceptance test written before the work, whose failure
  values are published.
- **Running is not the bar.** Being able to write it again from a blank file
  is.
- **Every check has been seen to fail.** Each one is broken on purpose before
  it is trusted. A check that cannot fail is worse than no check.

The measurements behind these rules, and every decision that changed the
roadmap, are in [`DECISIONS.md`](DECISIONS.md).

## Before the roadmap

In its own repository: **[`unix-toolbox`](https://github.com/maximecoia/unix-toolbox)**. Four Unix
utilities rebuilt in C on the system calls: `mini_echo`, `mini_cat`, `mini_cp`
and `mini_wc`. The rule that every check is seen to fail holds there too. The
utilities were broken on purpose fourteen ways, and the tests catch thirteen.
That includes short writes and failing reads that no shell test can provoke,
reached by rebuilding the utilities with `write()` and `read()` redirected at
compile time.

## What is not here

**The 42 work in progress.** The subject PDFs are the school's and stay out.
A project's code comes in only after the school validates it, as handed in,
and the step folders that led to it stay out. Two projects are shown another
way: Born2beroot's disk stays on the campus machine, so its folder holds the
same server rebuilt on my Mac, and NetPractice's answers are generated from my
login and mean nothing without the levels they answer, so its folder explains
the project instead. This repository
is also the tree the grader reads, so unfinished work here would go public by
accident. The `.gitignore` refuses it by name, from the curriculum's own
list. What is built on top of the projects, like the C inference engine,
lands here.

**Other people's assignments.** The book, its corpus and CS336 stay in their
own repositories. Only my answers to them are here, credited below. MIT
6.5840's labs are the exception: the course asks that solutions not be
published, so my answers stay private and only their state shows here.

**The private corpus.** The notes, lessons and study sheets that produce this
work stay private. What is published is the code typed by hand and the checks
that grade it.

## How this is verified

[`tools/check.py`](tools/check.py) asks three questions of this repository,
using nothing but this repository. Does the published Python parse? Do the
links between these pages resolve, anchors included? Does `.gitignore` agree
with what git actually tracks? Each question was proven able to fail before
being trusted, and a workflow runs all three on every push.

The pages that describe the work are generated, not written: the phase pages,
the counters, the roadmap line, the module badges and the tree below. They are read from the
curriculum, from the graders and from what git publishes. Each time this page
drifted in the past, the cause was a figure copied by hand. A page that reads
its sources cannot drift without them.

## Layout

One folder per phase, and inside it one folder per sub-module.

<!-- arbre: written by carte_phases.py from what git publishes. Do not edit by hand. -->
```
.gitattributes             keeps the notebooks out of the language statistics
.github/                   the workflow that runs tools/check.py on every push
.gitignore                 what stays out, and why: 42 subjects above all
DECISIONS.md               the decisions that changed the roadmap, with their evidence
LICENSE                    MIT, and the credits owed are in Sources and licence below
MATHS.md                   the maths, module by module, and what they measured
PYTHON.md                  the Python foundation, exercise by exercise
README.md                  this page: what ML Systems is, the roadmap, and where it stands
assets/                    the roadmap line and the badges: the 2026 school projects', the roadmap's own, and the script that draws them
tools/                     the checks this repository can run on itself
ms-00-foundations/         the bases, Python and maths, closed on 2 October 2026
    README.md              its sub-modules in the order of the work, and their state
    py-01-basics/          correct answers out of input you do not control
    py-02-advanced/        types that make the wrong answer unrepresentable
    py-03-ship/            the result, installable and on the PATH
    mth-01-algebra/        vectors and matrices by hand, before any library
    mth-02-probability/    a simulator held against its closed forms
    mth-03-statistics/     whether two series really differ, and how often that is wrong
    rte-01-puzzles/        Sasha Rush's twenty-one puzzles, solved and credited
    l1-01-gpt-corpus/      L1: the GPT, its training on Jules Verne, and its acceptance test
    rte-route-l1/          the route's chapters, answers to Raschka's book
ms-01-c-core/              the graded C of the common core, school milestones 1 to 3
    README.md              its sub-modules in the order of the work, and their state
    c-01-libft/            libft, the C library validated at defense, as handed in
    c-02-printf/           ft_printf, the formatter validated at defense, as handed in
    c-03-gnl/              get_next_line, validated at defense, as handed in
    c-04-pushswap/         push_swap, validated at defense, as handed in
ms-02-python-sysadmin/     Python, administration, network, school milestone 4
    README.md              its sub-modules in the order of the work, and their state
    t42-01-piscine-python/ the Python piscine, its validated modules
    sh-01-b2br/            Born2beroot, validated, rebuilt on a Mac
    sh-02-netpractice/     NetPractice, validated, the project explained
ms-03-inference-basics/    measured inference, the basics, Maxime, L2 after the first applications
    README.md              its sub-modules in the order of the work, and their state
    mes-01-stopwatch/      a function timed without being fooled by noise or warm-up
    mes-02-magnitudes/     orders of magnitude, estimated before any code
    mes-03-profiler/       the costly function found, and the fix proven
    inf-01-serve/          an inference engine queried and timed under a written protocol
    inf-02-prefill-decode/ prefill and decode told apart, and a cost model from them
    inf-03-llama/          RMSNorm, SwiGLU and RoPE, through CS336's public suite
    inf-04-kv-cache/       what the KV cache saves in time and costs in memory
    inf-05-quantize/       reduced precision, its speed against its perplexity
    inf-06-harness/        N requests in flight, and figures no trap can skew
    inf-07-saturation/     the breaking point, and the physical limit that sets it
ms-04-infrastructure/      school and the front door, in progress
    README.md              its sub-modules in the order of the work, and their state
    ops-01-operations/     llama-server on a local Kubernetes, read by Prometheus, and its outage written up
ms-05-contribution/        the school's AI projects, entering vLLM, its page only
ms-06-service/             agents, network, the service, its page only
ms-07-cpu/                 the C engine, parallelism on CPU, after the common core
    README.md              its sub-modules in the order of the work, and their state
    c-06-engine/           the inference engine in C, its first step written ahead
ms-08-profiling/           profiling, predict then measure, its page only
ms-09-kernel/              the first kernel, in CUDA and Triton, its page only
ms-10-cuda/                CUDA down to the assembly, its page only
ms-11-scale/               precision, several GPUs, evaluation, its page only
```
<!-- /arbre -->

## Sources and licence

The route: Sebastian Raschka, *Build a Large Language Model (From Scratch)*
([`rasbt/LLMs-from-scratch`](https://github.com/rasbt/LLMs-from-scratch)) ·
Sasha Rush, [Tensor Puzzles](https://github.com/srush/Tensor-Puzzles).

Further on: Stanford CS336, *Language Modeling from Scratch*
([`stanford-cs336`](https://github.com/stanford-cs336)). Its first assignment
grades three pieces of `ms-03-inference-basics`, and its second is planned in
`ms-11-scale`. MIT 6.5840, *Distributed Systems*
([pdos.csail.mit.edu/6.824](https://pdos.csail.mit.edu/6.824/)): its labs 1
and 2 and their tests grade `ds-01-mapreduce-kv` in `ms-04-infrastructure`.

The road that was taken off, [described here](DECISIONS.md#zero-to-hero-and-why-it-left):
the Zero to Hero lectures, notebooks and datasets are Andrej Karpathy's, under
the MIT licence: [karpathy/nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero),
[karpathy/micrograd](https://github.com/karpathy/micrograd),
[karpathy/makemore](https://github.com/karpathy/makemore). What was built from
them here was typed, not copied, and it remains in this repository's history.

Everything else is original work, under the MIT licence.
