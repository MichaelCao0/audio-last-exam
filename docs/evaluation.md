# Evaluation guide

[Run the benchmark](../README.md#run) · [Browse all tasks](../tasks/README.md) · [Review criteria](../tasks/BAD_CASES.md)

## Running an evaluation

The first build downloads the base image and dependencies. Each task runs with networking disabled. Configure your agent and model before starting the evaluation. The agent should see only the task instructions and the inputs in `/workspace`. Keep reference answers, verification evidence, and other tasks out of its view.

Use `-p` to select a task directory or the entire `tasks` directory. The `-n` option sets the maximum number of concurrent trials. To try your configured model on one task before running the full benchmark, replace `AGENT_NAME` and `MODEL_ID` in this command.

```bash
harbor run -p tasks/sport-badminton-contact-001 -a AGENT_NAME -m MODEL_ID -n 1
```

## Submissions and scoring

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `answer`. Follow the task instructions for the required type and order. For a task that asks for an integer count, a submission might look like this.

```json
{"answer": 3}
```

The verifier awards **1** only if every required part is correct. A missing answer, a malformed submission, or any incorrect part scores **0**. Record timeouts and execution failures separately.

Numeric tolerances include both endpoints unless the task specifies a strict bound. In the [ball position task](../tasks/phys-ball-stop-001/instruction.md), the error must be **less than 3 cm on each axis**. An error of exactly 3 cm on either axis fails. Each task’s `tests/gt.json` defines the accepted answers, aliases, and ordering rules.

Harbor stores each run under `jobs/`. The verifier writes two files inside the task environment.

| File | Contents |
| --- | --- |
| `/logs/verifier/reward.txt` | Binary score, `0` or `1` |
| `/logs/verifier/report.json` | Verdict and reason |

## Audio and visual inputs

All WAV files use 48 kHz, 16-bit stereo PCM. For localization tasks, check that the two channels contain meaningful differences. Only the [gear motion task](../tasks/ind-gear-motion-001/) also includes synchronized sound in its MP4. All other videos are silent.

**Audio Only** tasks provide a recording without a visual input. **Joint Audio-Visual Reasoning** tasks pair audio with video or still images, including diagrams. The visual evidence varies by task.

- **Opening views and forecasts.** In both rolling-ball tasks and both roulette tasks, the audio and video end before the outcome is shown.
- **Synchronized clips.** The [seated heart rate task](../tasks/med-rppg-seated-001/) pairs speech with video throughout three clips. Each [infant needs task](../tasks/med-infant-needs-001/) pairs three video clips with the original cries. In the [watermelon task](../tasks/bio-watermelon-ripeness-001/), the model must match the taps to a melon and predict its ripeness in all four clips.
- **Masked views.** The [frog chorus](../tasks/bio-frog-chorus-001/), [mouse wheel](../tasks/comm-scroll-divider-001/), and [ball maze](../tasks/game-maze-sweeps-001/) tasks hide the target area during the event while the original audio continues.

## Interpreting results

Report the **22 standard tasks** and **141 exploratory tasks** separately. For exploratory tasks, the recorded outcome is verifiable even when the supplied input leaves several possibilities open. A video may clearly show which side of a coin landed face up even if the sound provides little predictive information.

### Development and test splits

Keep tasks that share a source recording in the same split. Each task’s `metadata.json` lists its sources and overlapping excerpts. Keep the three walking tasks ([1](../tasks/daily-walking-weight-001/), [2](../tasks/daily-walking-weight-002/), [3](../tasks/daily-walking-weight-003/)) together because their distinct recordings feature the same two people.

The following pairs use the same recording, question, prediction window, and answer. Compare the two versions to measure how visual context affects performance.

| Forecast | Audio Only | Joint Audio-Visual Reasoning |
| --- | --- | --- |
| Falling tree | [Audio](../tasks/forensics-tree-fall-002/) | [Audio and video](../tasks/forensics-tree-fall-av-002/) |
| Breaking branch | [Audio](../tasks/forensics-iced-branch-002/) | [Audio and video](../tasks/forensics-iced-branch-av-002/) |

Keep the [other tree excerpt](../tasks/forensics-tree-fall-001/) with the falling-tree pair. It comes from the same recording and overlaps the forecast window.

### Wind estimates

Neither wind task has a wind measurement for the specific clip. [W06](../tasks/geo-wind-direction-001/) scores the runner’s heading and compares the wind estimate with the weather reported for the entire outing. [W02](../tasks/geo-wind-direction-002/) has no wind report and scores only the two headings and the louder leg.

## Sources and evidence

The benchmark draws on 253 sources. Task packages contain evaluation inputs and verification evidence. Full source recordings are excluded. Each `metadata.json` records attribution, hashes, source intervals, and an evidence index.

| Source | Count |
| --- | ---: |
| Online videos | 167 |
| Recordings supplied by task authors | 37 |
| [KORDS](ale-sources.md) | 5 |
| [SENS3](SENS3-NOTICE.txt) | 12 |
| [MosquiTUNER](../tasks/bio-mosquito-flight-001/metadata.json) | 12 |
| [EnesBabyCries1](../tasks/med-infant-cry-001/metadata.json) | 12 |
| [365 Sound Actions](https://doi.org/10.5281/zenodo.25398502) | 2 |
| [URMP](../tasks/music-missing-performer-001/CREDITS.md) | 6 |
| **Total** | **253** |

SENS3 material is licensed under CC BY-NC 4.0. Rights remain with the original creators. Check permissions before redistribution.

## Validation

Run the [local verification script](../scripts/verify.py) from the repository root to load every task with Harbor and test its reference solution and grader in a temporary workspace.

```bash
python scripts/verify.py --harbor
```

To check the full scoring pipeline in Docker, run the reference agent on all tasks. The `oracle` agent submits the supplied answers. Keep its results separate from model scores.

```bash
harbor run -p tasks -a oracle -n 2
```

Harbor 0.31.0 loaded all **163 task packages**. The local verification script passed **3,840 grading checks**. The audiovisual tasks on friction, sugar water, walking, infant needs, watermelon ripeness, falling trees, and breaking branches also passed reference-answer and empty-submission checks in offline containers. These local checks do not establish full-suite container or model results.
