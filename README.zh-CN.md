<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

<h1 align="center">Audio’s <em>Last</em> Exam</h1>

<p align="center"><strong>A Joint Audio-Visual Reasoning Benchmark for Superhuman Auditory Intelligence</strong></p>

**Audio’s Last Exam（ALE）** 是一套原生多模态评测基准，用于检验 AI 的听觉能力能否超越人类。我们用它来评测前沿编程智能体和多模态智能体。即使是受过专业训练的听众，也很难稳定答对这些题目。我们希望回答两个问题。

- **AI 能比我们多听见多少？**
- **听到完全相同的声音，AI 能比我们多听懂多少？**

<p align="center"><img src="media/overview.webp" width="100%" alt="Audio’s Last Exam"></p>

<p align="center"><a href="#main-results">主要结果</a> · <a href="#key-findings">主要发现</a> · <a href="#domains">领域分布</a> · <a href="tasks/README.zh-CN.md">全部任务</a> · <a href="#run">运行评测</a></p>

<a id="abilities"></a>
<a id="examples"></a>

Audio’s *Last* Exam `v0.1.0` 基于 **253 份原始素材** 构建了 **163 道听觉推理题**，覆盖 **11 个领域**。所有任务均按 [Harbor 任务格式 1.4](https://harborframework.com/) 封装，配有参考解答。

我们从任务设计之初就考虑了隐私保护。**145 道题** 严格遵守不出现人脸的要求，另有 **18 道题** 使用公开媒体素材，属于例外情况。

<details>
<summary><strong>任务设计与示例</strong></summary>

为了检验 AI 在哪些方面可能超越人类，我们从三个维度考察人的听觉感知与推理能力。每道题按这三个维度标注能力标签，模型的通过率则按[主要结果](#main-results)中的两大类汇总。

#### 感知灵敏度（Sensitivity）

你能从噪声中听到微弱的声音，分辨两种声音的细微差异，或捕捉转瞬即逝的声响吗？

在 [`daily-grinder-load-001`](tasks/daily-grinder-load-001/) 中，你会听到同一台磨豆机的两段录音，**每段 8 秒**。豆量不同，咖啡豆彼此碰撞的声音也会有细微差别。在电机**响亮而持续的轰鸣声**中，你还能听出这点差别吗？哪一段开始时，磨豆仓里剩下的整颗咖啡豆更多？

#### 信息处理容量（Capacity）

当声音相互重叠，或在极短的时间内接连响起时，你能同时分辨、追踪并理解多少个声音事件？

在 [`ind-banknote-count-001`](tasks/ind-banknote-count-001/) 中，点钞机从启动到停下只用了 **6 秒**。纸币一张接一张地穿过滚轮，翻动声几乎连成一片。你看不到显示屏，也听不到机器最后的报数。仅凭这段声音，你能一张不差地数出这叠纸币有多少张吗？

#### 逆向推断能力（Decoding）

听到一种声音，你能还原发声的过程，读懂它传递的信息吗？模型需要结合声音的特征、随时间变化的规律和领域知识，推断声音是怎么产生的、代表什么。

在 [`comm-keyboard-text-003`](tasks/comm-keyboard-text-003/) 中，一把青轴键盘和一把红轴键盘同时响起。短短 **2.3 秒** 内，两串密集的敲击声交织在一起。你能排除红轴键盘的干扰，按顺序写出青轴键盘上敲出的**四个英文单词**吗？

#### 能力标签与题数

[任务清单](tasks/README.zh-CN.md)列出了每道题的能力标签。一道题可以有多个标签，因此各项题数有重叠。

| 能力维度 | 细分能力及题数 |
| :--- | :--- |
| **感知灵敏度** | 极短瞬态（18 题）、细小空间差异（16 题）、细小时序差异（29 题）、细小声学差异（94 题）、掩蔽下的弱声（14 题） |
| **信息处理容量** | 跨时间关联（75 题）、多声源追踪及关联（36 题）、密集事件注意与处理（23 题） |
| **逆向推断能力** | 规律与物理推断（75 题）、跨领域知识关联（74 题）、行为过程重建（25 题）、空间环境重建（27 题） |

</details>

<a id="main-results"></a>

## 主要结果

我们在 **High** 推理强度下，用全部 **163 道题** 评测了 **11 个模型**。每个任务环境均禁用网络。每题只有通过（`1`）和未通过（`0`）两种结果，表中百分比表示通过率。**粗体**标出 High 组各列的最高通过率。GPT-6.3 Astra 的 Ultra 结果单独列出。

- **Hear the Unheard（60 题）** 考察模型能否分离重叠的声音、定位声源或判断声源数量，以及分辨音高、音色或时序上的细微差异。
- **Decode the Unspoken（113 题）** 考察模型能否从声音中推断隐藏属性、还原动作或信息，以及预测接下来会发生什么。

其中 **10 道题** 同时考察两类能力。计算分项通过率时，两类各计一次。计算总通过率时，每题只计一次。

| 模型 | 推理强度 | 总通过率（163 题） | Hear the Unheard（60 题） | Decode the Unspoken（113 题） |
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

**Ultra 强度下的补充评测**

| 模型 | 推理强度 | 总通过率（163 题） | Hear the Unheard（60 题） | Decode the Unspoken（113 题） |
| :--- | :---: | ---: | ---: | ---: |
| GPT-6.3 Astra | Ultra | 38.0% | 43.3% | 35.4% |

> 通过率根据[交互式排行榜](https://audio-last-exam.github.io/leaderboard/)的逐题结果计算。未作答的题目、MiniMax M4 的 2 个无法评估的回答，以及 Gemini 4 Neon 的 8 个估算结果均按未通过处理。

<a id="key-findings"></a>

### 主要发现

- **在 High 强度下，有 72 道题没有模型答对。** 其余 **91 道题** 至少有一个模型答对。GPT-6.3 Astra 的总通过率最高，为 **29.4%（48/163）**。
- **GPT-6.3 Astra 在 High 组的两项通过率均居首位。** 它在 Hear the Unheard 上答对 **21/60 题（35.0%）**，在 Decode the Unspoken 上答对 **31/113 题（27.4%）**。11 个模型在这两类题上的平均通过率分别为 **18.2%** 和 **20.0%**。
- **从 High 提升到 Ultra 后，GPT-6.3 Astra 的总通过率提高了 8.6 个百分点。** 它答对了此前未通过的 21 道题，其中 9 道在 High 组没有任何模型答对。同时，它也答错了在 High 下答对的 7 道题，答对的题数**净增 14 道**。

<a id="domains"></a>
<a id="scenes"></a>

## 领域分布

**104 道纯音频题（Audio Only）** 只提供声音。**59 道视听联合推理题（Joint Audio-Visual Reasoning）** 同时提供声音和视觉信息，其中 53 道配有视频，6 道配有静态图片。

每道题只归入一个主要领域。任务 ID 的格式为 `{domain}-{task}-{nnn}`。

| 领域 | 前缀 | 题数 | 占比 | 纯音频 | 视听联合推理 |
| :--- | :---: | ---: | ---: | ---: | ---: |
| **[物质科学](tasks/README.zh-CN.md#phys)** | `phys-*` | **21** | 12.9% | 15 | 6 |
| **[医疗健康](tasks/README.zh-CN.md#med)** | `med-*` | **14** | 8.6% | 9 | 5 |
| **[生物与农食](tasks/README.zh-CN.md#bio)** | `bio-*` | **15** | 9.2% | 12 | 3 |
| **[工业制造](tasks/README.zh-CN.md#ind)** | `ind-*` | **18** | 11.0% | 8 | 10 |
| **[建筑与地球科学](tasks/README.zh-CN.md#geo)** | `geo-*` | **14** | 8.6% | 7 | 7 |
| **[竞技体育](tasks/README.zh-CN.md#sport)** | `sport-*` | **11** | 6.7% | 7 | 4 |
| **[棋牌与魔术游艺](tasks/README.zh-CN.md#game)** | `game-*` | **20** | 12.3% | 11 | 9 |
| **[音乐与声学](tasks/README.zh-CN.md#music)** | `music-*` | **6** | 3.7% | 3 | 3 |
| **[语言与人机交互](tasks/README.zh-CN.md#comm)** | `comm-*` | **10** | 6.1% | 8 | 2 |
| **[安全取证与鉴真](tasks/README.zh-CN.md#forensics)** | `forensics-*` | **13** | 8.0% | 9 | 4 |
| **[日常生活与行为](tasks/README.zh-CN.md#daily)** | `daily-*` | **21** | 12.9% | 15 | 6 |
| **合计** | **11 个领域** | **163** | **100%** | **104** | **59** |

<a id="run"></a>
<a id="run-and-score"></a>

## 运行评测

在 Linux 上启动 Docker，使用 Python 3.12，在仓库根目录打开 Bash。

**1. 检查运行环境。** 安装 Harbor，用 `oracle` 运行一道题。它会提交参考答案，供你检查判分流程。

```bash
python -m pip install harbor==0.31.0
harbor run -p tasks/sport-badminton-contact-001 -a oracle -n 1
```

**2. 评测模型。** 将 `AGENT_NAME` 和 `MODEL_ID` 替换为已配置的智能体和模型名称，运行全部 163 道题。

```bash
harbor run -p tasks -a AGENT_NAME -m MODEL_ID -n 2
```

Harbor 将结果保存在 `jobs/` 目录下。[判分规则、数据来源与验证方法](docs/evaluation.zh-CN.md)
