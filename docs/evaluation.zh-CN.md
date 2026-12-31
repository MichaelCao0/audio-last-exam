# 评测指南

[运行评测](../README.zh-CN.md#run) · [全部任务](../tasks/README.zh-CN.md) · [复审标准](../tasks/BAD_CASES.zh-CN.md)

## 运行评测

首次构建需要下载基础镜像和依赖。任务运行时禁用网络。请先配置智能体和模型，并将它们能看到的内容限制在题面和 `/workspace` 下的输入文件。参考答案、核验证据和其他任务应与被测智能体隔离。

`-p` 指定单个任务目录或整个 `tasks` 目录，`-n` 设置最大并发试验数。如果想在运行全套评测前先试一道题，请将下列命令中的 `AGENT_NAME` 和 `MODEL_ID` 替换为已配置的智能体和模型名称。

```bash
harbor run -p tasks/sport-badminton-contact-001 -a AGENT_NAME -m MODEL_ID -n 1
```

## 提交与判分

模型将只含 `answer` 字段的 UTF-8 JSON 对象写入 `/workspace/answer.json`。答案的数据类型和顺序以题面为准。要求返回整数的计数题可以采用下面的格式。

```json
{"answer": 3}
```

所有必答项都正确才记为 **1**。未作答、格式错误或任一必答项错误都记为 **0**。超时和运行故障应单独记录。

除非题面另有规定，数值容差包含区间两端。例如，[小球停止位置题](../tasks/phys-ball-stop-001/instruction.md)要求**每个坐标轴上的误差都小于 3 厘米**。任一坐标轴的误差恰好等于 3 厘米也不通过。每道题的 `tests/gt.json` 定义了可接受的答案、别名和顺序规则。

Harbor 将每次运行的结果保存在 `jobs/` 下。评分器还会在任务环境中写入两个文件。

| 文件 | 内容 |
| --- | --- |
| `/logs/verifier/reward.txt` | 判分结果，`0` 或 `1` |
| `/logs/verifier/report.json` | 判定及原因 |

## 音频与视觉输入

所有 WAV 文件均采用 48 kHz、16 位双声道 PCM 格式。涉及空间定位时，应检查左右声道是否存在有效差异。只有[齿轮运转题](../tasks/ind-gear-motion-001/)的 MP4 同时内嵌了同步原声，其余视频均为静音，需搭配对应的音频使用。

**纯音频题（Audio Only）** 只提供录音。**视听联合推理题（Joint Audio-Visual Reasoning）** 同时提供录音和视频或静态图片，包括赛道图等示意图。不同任务提供的视觉线索各有侧重。

- **开场画面与预测。** 两道小球滚动题和两道轮盘题的音视频都在结果揭晓前结束。
- **全程同步的片段。** [坐姿心率估计题](../tasks/med-rppg-seated-001/)提供三段全程同步的语音和画面。每道[婴儿需求判断题](../tasks/med-infant-needs-001/)包含三段实拍画面和原始哭声。[听声选瓜题](../tasks/bio-watermelon-ripeness-001/)要求先找出敲击动作与声音同步的瓜，再判断生熟。四段全部答对才通过。
- **局部遮挡。** [青蛙合唱题](../tasks/bio-frog-chorus-001/)、[鼠标滚轮题](../tasks/comm-scroll-divider-001/)和[钢珠入孔题](../tasks/game-maze-sweeps-001/)在关键时段遮住目标区域，保留连续原声。

## 如何解读结果

分析题型差异时，分别报告 **22 道常规题**和 **141 道探索题**的表现。探索题的真实结果可以复核，但给定线索未必足以唯一确定答案。例如，原片可以清楚地显示硬币落地时哪一面朝上，仅凭录音却可能很难预测这一结果。

### 划分开发集与测试集

共享任一原始素材的任务应放在同一组。每道题的 `metadata.json` 都记录了原片和重叠片段。三道步态与体重题（[第 1 题](../tasks/daily-walking-weight-001/)、[第 2 题](../tasks/daily-walking-weight-002/)、[第 3 题](../tasks/daily-walking-weight-003/)）使用不同录像，但拍摄的是同一对受试者，因此也应分在同一组。

下列每对任务都使用相同的录音、问题、预测时间窗和答案。比较同一对任务的两种输入，可以观察视觉信息对表现的影响。

| 预测任务 | 纯音频 | 视听联合推理 |
| --- | --- | --- |
| 倒树 | [录音](../tasks/forensics-tree-fall-002/) | [音频和视频](../tasks/forensics-tree-fall-av-002/) |
| 折枝 | [录音](../tasks/forensics-iced-branch-002/) | [音频和视频](../tasks/forensics-iced-branch-av-002/) |

[另一段倒树录音](../tasks/forensics-tree-fall-001/)来自同一原片，并覆盖了部分预测时间窗，应与上表中的倒树题分在同一组。

### 风向题的判分

两道题都没有片段级的现场测风数据。[W06](../tasks/geo-wind-direction-001/) 核对跑者朝向，并将来风估计与整趟跑步的天气记录对照。[W02](../tasks/geo-wind-direction-002/) 缺少天气记录，只核对两段跑向和低频声较响的片段。

## 数据来源与证据

评测共使用 253 份原始素材。任务包包含评测输入和核验证据，完整原片不随题目发布。每道题的 `metadata.json` 记录了素材来源、文件哈希、使用的时间段和证据索引。

| 来源 | 数量 |
| --- | ---: |
| 网络视频 | 167 |
| 出题者提供的录音 | 37 |
| [KORDS](ale-sources.md) | 5 |
| [SENS3](SENS3-NOTICE.txt) | 12 |
| [MosquiTUNER](../tasks/bio-mosquito-flight-001/metadata.json) | 12 |
| [EnesBabyCries1](../tasks/med-infant-cry-001/metadata.json) | 12 |
| [365 Sound Actions](https://doi.org/10.5281/zenodo.25398502) | 2 |
| [URMP](../tasks/music-missing-performer-001/CREDITS.md) | 6 |
| **合计** | **253** |

SENS3 素材采用 CC BY-NC 4.0 许可。素材版权归原作者，重新分发前需核对授权。

## 验证方法

在仓库根目录运行[本地校验脚本](../scripts/verify.py)，用 Harbor 加载每道题，并在临时工作目录中测试参考解答与评分器。

```bash
python scripts/verify.py --harbor
```

要在 Docker 中检查完整判分流程，可以对所有任务运行参考智能体 `oracle`。它会提交随题提供的参考答案，其结果应与模型评测成绩分开记录。

```bash
harbor run -p tasks -a oracle -n 2
```

Harbor 0.31.0 成功加载了全部 **163 个任务包**。本地校验脚本的 **3,840 项判分检查**全部通过。摩擦系数、糖水判断、步态与体重、婴儿需求判断、听声选瓜、倒树和折枝预测的音视频题还在断网容器中通过了参考答案和空提交测试。这些检查用于验证任务包和判分流程，模型通过率见[主要结果](../README.zh-CN.md#main-results)。
