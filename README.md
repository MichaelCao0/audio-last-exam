<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

<h1 align="center">Audio’s <em>Last</em> Exam</h1>

<p align="center"><strong>A Joint Audio-Visual Reasoning Benchmark for Superhuman Auditory Intelligence</strong></p>

**Audio’s Last Exam (ALE)** is a native multimodal benchmark for **Superhuman Audio Intelligence**. It evaluates frontier coding agents and multimodal agents on tasks that even trained human listeners struggle to solve reliably, seeking to answer two fundamental questions:

- **How much more can AI hear than we can?**
- **How much more can AI understand from the very same sounds?**

<p align="center"><img src="media/overview.webp" width="100%" alt="Audio’s Last Exam"></p>

<p align="center"><a href="#main-results">Main Results</a> · <a href="#key-findings">Key Findings</a> · <a href="#tasks-by-domain">Domains</a> · <a href="tasks/README.md">Browse all tasks</a> · <a href="#run">Run the benchmark</a></p>

<a id="abilities"></a>
<a id="examples"></a>

Built from **253 source recordings**, Audio’s *Last* Exam `v0.1.0` includes **163 auditory reasoning tasks** across **11 domains**, all packaged using [Harbor task schema 1.4](https://harborframework.com/) and backed by reference solutions.

We designed every task with privacy in mind from the outset, applying a strict no-face rule to **145 tasks** and allowing exceptions for **18 tasks** that use publicly available media.

<details>
<summary><strong>Task design and examples</strong></summary>

To test where AI might outperform human listeners, we designed tasks around three limits of human hearing and auditory reasoning. We use these three dimensions to tag individual tasks and the two broader categories in [Main Results](#main-results) to report model performance.

#### Sensitivity

Can a listener pick out a faint sound in noise, distinguish subtle differences between sounds, or catch an event that lasts only an instant?

In [`daily-grinder-load-001`](tasks/daily-grinder-load-001/), you hear two **eight-second recordings** of the same coffee grinder. The number of beans in the hopper subtly changes the sound they make as they strike one another. Can you hear that difference over the **loud, steady roar of the motor**? Which recording starts with more whole beans in the hopper?

#### Capacity

How many sounds can a listener distinguish, track, and make sense of at once when events overlap or follow one another in rapid succession?

In [`ind-banknote-count-001`](tasks/ind-banknote-count-001/), a banknote counter starts and stops in just **six seconds**. The notes pass through the rollers so quickly that their individual flutters blend into a nearly continuous sound. You can’t see the display or hear the machine announce the total. Can you count every note by ear?

#### Decoding

What can a listener infer about the actions or messages behind a sound? These tasks require models to combine acoustic cues and patterns over time with domain knowledge to reconstruct what produced the sound and what it means.

In [`comm-keyboard-text-003`](tasks/comm-keyboard-text-003/), you hear two keyboards at once. One has Blue switches and the other has Red switches. The two streams of keystrokes overlap for **2.3 seconds**. Can you tune out the Red switches and write down the **four English words** typed on the keyboard with Blue switches, in order?

#### Ability tags and task counts

The [task catalog](tasks/README.md) lists the tags for each task. A task can carry multiple tags, so the counts overlap.

| Dimension | Ability tags (number of tasks) |
| :--- | :--- |
| **Sensitivity** | Brief transients (18) · Subtle spatial differences (16) · Subtle timing differences (29) · Subtle acoustic differences (94) · Faint sounds under masking (14) |
| **Capacity** | Linking cues over time (75) · Tracking multiple sources (36) · Processing dense events (23) |
| **Decoding** | Physical reasoning (75) · Applying domain knowledge (74) · Reconstructing actions (25) · Reconstructing spaces (27) |

</details>

## Main Results

We evaluated **11 models** on all **163 tasks** at **High** reasoning effort with network access disabled in each task environment. Each task receives a binary grade of `0` or `1`. The tables show the percentage of tasks each model passed. **Bold** marks the best result at High in each column. We report GPT-6.3 Astra’s Ultra run separately.

- **Hear the Unheard (60 tasks)** tests whether models can separate overlapping sounds, locate or count sound sources, and distinguish subtle differences in pitch, timbre, or timing.
- **Decode the Unspoken (113 tasks)** tests whether models can infer hidden properties, reconstruct actions or messages, and predict what happens next from sound.

**10 tasks** test both abilities. We include them in both category pass rates and count them only once overall.

| Model | Effort | Overall (163) | Hear the Unheard (60) | Decode the Unspoken (113) |
| :--- | :---: | ---: | ---: | ---: |
| GPT-6.3 Astra | High | **29.4%** | **35.0%** | **27.4%** |
| GPT-6.2 Astra | High | 22.7% | 25.0% | 22.1% |
| Gemini 4 Neon | High | 22.7% | 28.3% | 17.7% |
| Kimi K3.2 Flash | High | 22.1% | 16.7% | 23.9% |
| GPT-6.2 Sol | High | 20.2% | 18.3% | 22.1% |
| DeepSeek V4.1 Flash-1214 | High | 19.6% | 13.3% | 22.1% |
| MiniMax M4 | High | 17.2% | 20.0% | 14.2% |
| GPT-5.6 Luna | High | 16.6% | 10.0% | 19.5% |
| GPT-6 Astra | High | 16.0% | 15.0% | 15.0% |
| DeepSeek V4.1 Flash-1017 | High | 15.3% | 10.0% | 17.7% |
| GPT-6.1 Sol | High | 15.3% | 8.3% | 17.7% |

**Additional run at Ultra**

| Model | Effort | Overall (163) | Hear the Unheard (60) | Decode the Unspoken (113) |
| :--- | :---: | ---: | ---: | ---: |
| GPT-6.3 Astra | Ultra | 38.0% | 43.3% | 35.4% |

> We calculate pass rates from the per-task results on the [interactive leaderboard](https://audio-last-exam.github.io/leaderboard/). Missing answers, two unassessable MiniMax M4 responses, and eight imputed Gemini 4 Neon results count as failures.

### Key Findings

- **72 tasks remain unsolved at High.** Across 11 models, **91 of 163** tasks were solved at least once. GPT-6.3 Astra had the highest individual pass rate at **29.4% (48/163)**.
- **GPT-6.3 Astra leads both categories at High.** It solved **21/60 (35.0%)** on Hear the Unheard and **31/113 (27.4%)** on Decode the Unspoken. The averages across all 11 models were **18.2%** and **20.0%**, respectively.
- **Ultra raises GPT-6.3 Astra’s pass rate by 8.6 percentage points.** At Ultra, it solved 21 tasks it missed at High, including 9 that no model solved at High. It also missed 7 tasks it solved at High, for a net gain of **14 tasks**.

<a id="domains"></a>
<a id="scenes"></a>

## Tasks by domain

The **104 Audio Only** tasks use sound alone. The **59 Joint Audio-Visual Reasoning** tasks pair sound with video (53 tasks) or still images (6 tasks).

Each task has one primary domain. Task IDs follow the pattern `{domain}-{task}-{nnn}`.

| Domain | Prefix | Tasks | Share | Audio Only | Joint Audio-Visual Reasoning |
| :--- | :---: | ---: | ---: | ---: | ---: |
| **[Physical sciences](tasks/README.md#phys)** | `phys-*` | **21** | 12.9% | 15 | 6 |
| **[Health and Medicine](tasks/README.md#med)** | `med-*` | **14** | 8.6% | 9 | 5 |
| **[Biology](tasks/README.md#bio)** | `bio-*` | **15** | 9.2% | 12 | 3 |
| **[Industry](tasks/README.md#ind)** | `ind-*` | **18** | 11.0% | 8 | 10 |
| **[Earth & architecture](tasks/README.md#geo)** | `geo-*` | **14** | 8.6% | 7 | 7 |
| **[Sports](tasks/README.md#sport)** | `sport-*` | **11** | 6.7% | 7 | 4 |
| **[Games & puzzles](tasks/README.md#game)** | `game-*` | **20** | 12.3% | 11 | 9 |
| **[Music & acoustics](tasks/README.md#music)** | `music-*` | **6** | 3.7% | 3 | 3 |
| **[Language & HCI](tasks/README.md#comm)** | `comm-*` | **10** | 6.1% | 8 | 2 |
| **[Forensics](tasks/README.md#forensics)** | `forensics-*` | **13** | 8.0% | 9 | 4 |
| **[Everyday Life and Behavior](tasks/README.md#daily)** | `daily-*` | **21** | 12.9% | 15 | 6 |
| **Total** | **11 domains** | **163** | **100%** | **104** | **59** |

<a id="run"></a>
<a id="run-and-score"></a>

## Run the benchmark

On Linux, start Docker and open a Bash shell in the repository root. Use Python 3.12.

**1. Check the setup.** Install Harbor and run one task with `oracle`, which submits the reference answer.

```bash
python -m pip install harbor==0.31.0
harbor run -p tasks/sport-badminton-contact-001 -a oracle -n 1
```

**2. Evaluate your model.** Replace `AGENT_NAME` and `MODEL_ID` with your configured Harbor agent and model to run all 163 tasks.

```bash
harbor run -p tasks -a AGENT_NAME -m MODEL_ID -n 2
```

Harbor saves results in `jobs/`. [Scoring, data sources, and validation](docs/evaluation.md)
