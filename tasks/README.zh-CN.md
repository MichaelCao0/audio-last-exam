<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

# Audio’s *Last* Exam

**A Joint Audio-Visual Reasoning Benchmark for Superhuman Auditory Intelligence**

## 按领域查找任务

[返回主页](../README.zh-CN.md) · [任务清单](../catalog.json) · [判分与证据规则](BAD_CASES.zh-CN.md)

点击任务 ID 进入 Harbor 任务目录，点击中文题名查看英文题面。点击「核验」可查看原片来源、时间窗和证据帧。原片区间按播放顺序排列。

[物质科学](#phys) · [医疗健康](#med) · [生物与农食](#bio) · [工业制造](#ind) · [建筑与地球科学](#geo) · [竞技体育](#sport) · [棋牌与魔术游艺](#game) · [音乐与声学](#music) · [语言与人机交互](#comm) · [安全取证与鉴真](#forensics) · [日常生活与行为](#daily)

<a id="phys"></a>
### 物质科学 · 21 题

碰撞、流动、共振与运动规律。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`phys-bounce-count-001`](phys-bounce-count-001/) | [短窗口内的弹跳](phys-bounce-count-001/instruction.md) | 密集事件注意与处理 | 纯音频 · 0.21 s | 0.32–0.53 | [核验](phys-bounce-count-001/metadata.json) · 探索 |
| [`phys-bounce-time-001`](phys-bounce-time-001/) | [乒乓球的下一次触地](phys-bounce-time-001/instruction.md) | 极短瞬态<br>密集事件注意与处理<br>规律与物理推断 | 纯音频 · 0.3 s | 0.26–0.56 | [核验](phys-bounce-time-001/metadata.json) · 探索 |
| [`phys-bounce-time-002`](phys-bounce-time-002/) | [第二次落地还要多久](phys-bounce-time-002/instruction.md) | 极短瞬态<br>规律与物理推断 | 纯音频 · 0.45 s | 1.18–1.63 | [核验](phys-bounce-time-002/metadata.json) · 探索 |
| [`phys-bounce-time-003`](phys-bounce-time-003/) | [三种球的滞空时间](phys-bounce-time-003/instruction.md) | 极短瞬态<br>规律与物理推断 | 纯音频 · 1.32 s | 19.99–20.43 / 14.93–15.37 / 1.14–1.58 | [核验](phys-bounce-time-003/metadata.json) · 探索 |
| [`phys-initial-water-001`](phys-initial-water-001/) | [杯子里的第一股水](phys-initial-water-001/instruction.md) | 规律与物理推断 | 纯音频 · 4.09 s | 1.14–5.23 | [核验](phys-initial-water-001/metadata.json) · 探索 |
| [`phys-pour-volume-001`](phys-pour-volume-001/) | [注水量甲](phys-pour-volume-001/instruction.md) | 细小声学差异<br>规律与物理推断 | 纯音频 · 12.4 s | 8.0–20.4 | [核验](phys-pour-volume-001/metadata.json) · 探索 |
| [`phys-ramp-speed-001`](phys-ramp-speed-001/) | [斜板上的两次滚动](phys-ramp-speed-001/instruction.md) | 细小时序差异<br>多声源追踪及关联<br>规律与物理推断 | 纯音频 · 3.35 s | 0.84–2.34 / 1.4–2.9 | [核验](phys-ramp-speed-001/metadata.json) · 探索 |
| [`phys-resonator-001`](phys-resonator-001/) | [持续发声的物件](phys-resonator-001/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 12.5 s | 12.5–25.0 | [核验](phys-resonator-001/metadata.json) · 探索 |
| [`phys-sphere-count-001`](phys-sphere-count-001/) | [钢珠倾倒](phys-sphere-count-001/instruction.md) | 细小时序差异<br>多声源追踪及关联<br>密集事件注意与处理 | 纯音频 · 5.926 s | 20.1–26.026 | [核验](phys-sphere-count-001/metadata.json) · 探索 |
| [`phys-water-level-002`](phys-water-level-002/) | [听敲杯声还原水位](phys-water-level-002/instruction.md) | 细小声学差异<br>规律与物理推断 | 纯音频 · 6 s | 63.6–65.6 / 104.5–106.5 / 82.15–84.15 | [核验](phys-water-level-002/metadata.json) · 常规 |
| [`phys-coin-slide-value-002`](phys-coin-slide-value-002/) | [桌面滑动的硬币 · 乙](phys-coin-slide-value-002/instruction.md) | 细小声学差异<br>规律与物理推断<br>跨领域知识关联 | 纯音频 · 0.44 s | 4.42–4.86 | [核验](phys-coin-slide-value-002/metadata.json) · 探索 |
| [`phys-ball-stop-001`](phys-ball-stop-001/) | [小球的停止位置](phys-ball-stop-001/instruction.md) | 细小空间差异<br>跨时间关联<br>规律与物理推断<br>空间环境重建 | 音频与开头画面 · 14.2 s<br>画面 14.2 s | 0–14.2 | [核验](phys-ball-stop-001/metadata.json) · 探索 |
| [`phys-ball-range-001`](phys-ball-range-001/) | [两颗球滚动的远近](phys-ball-range-001/instruction.md) | 细小空间差异<br>跨时间关联<br>多声源追踪及关联<br>规律与物理推断<br>行为过程重建 | 音频与开头画面 · 12.7 s<br>画面 12.7 s | 0–12.7 | [核验](phys-ball-range-001/metadata.json) · 探索 |
| [`phys-friction-coefficient-011`](phys-friction-coefficient-011/) | [结合指尖动作和摩擦声估算动摩擦系数 1](phys-friction-coefficient-011/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断<br>跨领域知识关联 | 全程音视频 · 3 s | 9.41–12.41 | [核验](phys-friction-coefficient-011/metadata.json) · 探索 |
| [`phys-friction-coefficient-012`](phys-friction-coefficient-012/) | [结合指尖动作和摩擦声估算动摩擦系数 2](phys-friction-coefficient-012/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断<br>跨领域知识关联 | 全程音视频 · 3 s | 4.56–7.56 | [核验](phys-friction-coefficient-012/metadata.json) · 探索 |
| [`phys-friction-coefficient-013`](phys-friction-coefficient-013/) | [听五段指尖滑动声估算动摩擦系数（甲）](phys-friction-coefficient-013/instruction.md) | 细小声学差异<br>规律与物理推断<br>跨领域知识关联 | 纯音频 · 15 s | 27.63–30.63 / 24.95–27.95 / 4.48–7.48 / 23.42–26.42 / 25.16–28.16 | [核验](phys-friction-coefficient-013/metadata.json) · 探索 |
| [`phys-friction-coefficient-014`](phys-friction-coefficient-014/) | [听五段指尖滑动声估算动摩擦系数（乙）](phys-friction-coefficient-014/instruction.md) | 细小声学差异<br>规律与物理推断<br>跨领域知识关联 | 纯音频 · 15 s | 26.36–29.36 / 16.33–19.33 / 26.16–29.16 / 4.06–7.06 / 22.51–25.51 | [核验](phys-friction-coefficient-014/metadata.json) · 探索 |
| [`phys-gold-impact-001`](phys-gold-impact-001/) | [听敲击声辨真金与金包银 1](phys-gold-impact-001/instruction.md) | 细小声学差异<br>规律与物理推断<br>跨领域知识关联 | 纯音频 · 7.2 s | 28.201–28.341 / 21.143–21.283 / 52.06–52.2 / 34.337–34.477 / 34.618–34.758 / 410.081–410.221 | [核验](phys-gold-impact-001/metadata.json) · 探索 |
| [`phys-gold-impact-002`](phys-gold-impact-002/) | [听敲击声辨真金与金包银 2](phys-gold-impact-002/instruction.md) | 细小声学差异<br>规律与物理推断<br>跨领域知识关联 | 纯音频 · 7.2 s | 24.904–25.044 / 35.456–35.596 / 410.723–410.863 / 37.365–37.505 / 140.052–140.192 / 42.55–42.69 | [核验](phys-gold-impact-002/metadata.json) · 探索 |
| [`phys-sugar-water-001`](phys-sugar-water-001/) | [杯子里的液体是糖水吗？ · 1](phys-sugar-water-001/instruction.md) | 细小声学差异<br>规律与物理推断 | 全程音视频 · 6.827 s | 0–6.827 | [核验](phys-sugar-water-001/metadata.json) · 探索 |
| [`phys-sugar-water-002`](phys-sugar-water-002/) | [杯子里的液体是糖水吗？ · 2](phys-sugar-water-002/instruction.md) | 细小声学差异<br>规律与物理推断 | 全程音视频 · 5.269 s | 0–5.269 | [核验](phys-sugar-water-002/metadata.json) · 探索 |

<a id="med"></a>
### 医疗健康 · 14 题

面向医疗辅助与日常健康管理，涵盖心肺听诊、心率与睡眠监测、吞咽与言语分析，以及婴儿哭声识别。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`med-beat-tracking-001`](med-beat-tracking-001/) | [三分钟心音中的稀疏事件](med-beat-tracking-001/instruction.md) | 跨时间关联<br>细小时序差异<br>密集事件注意与处理<br>掩蔽下的弱声 | 纯音频 · 198 s | 9–207 | [核验](med-beat-tracking-001/metadata.json) · 探索 |
| [`med-cycling-heart-rate-002`](med-cycling-heart-rate-002/) | [从骑行画面和呼吸声估计心率](med-cycling-heart-rate-002/instruction.md) | 掩蔽下的弱声<br>跨时间关联<br>跨领域知识关联 | 全程音视频 · 30 s | 1020–1050 | [核验](med-cycling-heart-rate-002/metadata.json) · 探索 |
| [`med-lung-match-001`](med-lung-match-001/) | [四段电子听诊录音配对](med-lung-match-001/instruction.md) | 细小声学差异<br>跨领域知识关联<br>跨时间关联 | 纯音频 · 23.35 s | 4 条独立录音，各 1–6.5 秒 | [核验](med-lung-match-001/metadata.json) · 常规 |
| [`med-monitor-rate-001`](med-monitor-rate-001/) | [警报交叠时的三段读数](med-monitor-rate-001/instruction.md) | 多声源追踪及关联<br>密集事件注意与处理<br>规律与物理推断<br>跨领域知识关联 | 纯音频 · 30.9 s | 77–87 / 31–41 / 161–171 | [核验](med-monitor-rate-001/metadata.json) · 常规 |
| [`med-rppg-seated-001`](med-rppg-seated-001/) | [说话时的坐姿心率估计](med-rppg-seated-001/instruction.md) | 细小时序差异<br>跨时间关联 | 全程音视频 · 30 s | 854–864 / 809–819 / 474–484 | [核验](med-rppg-seated-001/metadata.json) · 探索 |
| [`med-snoring-posture-001`](med-snoring-posture-001/) | [同一人的两种睡姿](med-snoring-posture-001/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联 | 纯音频 · 24.35 s | 79–91 / 30–42 | [核验](med-snoring-posture-001/metadata.json) · 探索 |
| [`med-speech-language-001`](med-speech-language-001/) | [两段日常问答](med-speech-language-001/instruction.md) | 跨时间关联<br>跨领域知识关联 | 纯音频 · 36.4 s | 12.56–29.16 / 21.88–40.96 | [核验](med-speech-language-001/metadata.json) · 探索 |
| [`med-throat-overlap-001`](med-throat-overlap-001/) | [重叠喉音中的吞咽](med-throat-overlap-001/instruction.md) | 掩蔽下的弱声<br>多声源追踪及关联<br>细小时序差异 | 纯音频 · 19 s | 0–2 (×5) + 3 段混音 | [核验](med-throat-overlap-001/metadata.json) · 常规 |
| [`med-infant-cry-001`](med-infant-cry-001/) | [从婴儿哭声判断需求 1](med-infant-cry-001/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联 | 纯音频 · 40 s | 88–98 / 116.5–126.5 / 342.7–352.7 / 3–13 | [核验](med-infant-cry-001/metadata.json) · 探索 |
| [`med-infant-cry-002`](med-infant-cry-002/) | [从婴儿哭声判断需求 2](med-infant-cry-002/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联 | 纯音频 · 40 s | 105–115 / 58.4–68.4 / 51.3–61.3 / 141.5–151.5 | [核验](med-infant-cry-002/metadata.json) · 探索 |
| [`med-infant-cry-003`](med-infant-cry-003/) | [从婴儿哭声判断需求 3](med-infant-cry-003/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联 | 纯音频 · 40 s | 56.8–66.8 / 31.4–41.4 / 32.1–42.1 / 97.4–107.4 | [核验](med-infant-cry-003/metadata.json) · 探索 |
| [`med-infant-needs-001`](med-infant-needs-001/) | [从婴儿表情和哭声判断需求 1](med-infant-needs-001/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联 | 全程音视频 · 10.56 s | 2.4–5.6 / 1.24–4.44 / 0.04–3.24 | [核验](med-infant-needs-001/metadata.json) · 探索 |
| [`med-infant-needs-002`](med-infant-needs-002/) | [从婴儿表情和哭声判断需求 2](med-infant-needs-002/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联 | 全程音视频 · 10.56 s | 3.92–7.12 / 72.04–75.24 / 2.88–6.08 | [核验](med-infant-needs-002/metadata.json) · 探索 |
| [`med-infant-needs-003`](med-infant-needs-003/) | [从婴儿表情和哭声判断需求 3](med-infant-needs-003/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联 | 全程音视频 · 10.56 s | 30.12–33.32 / 17.28–20.48 / 11.52–14.72 | [核验](med-infant-needs-003/metadata.json) · 探索 |

<a id="bio"></a>
### 生物与农食 · 15 题

物种、动物行为、食材与加工。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`bio-animal-footsteps-001`](bio-animal-footsteps-001/) | [换了地面之后](bio-animal-footsteps-001/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 4.73 s | 8.7–10.03 / 19.11–20.44 / 38.07–39.4 | [核验](bio-animal-footsteps-001/metadata.json) · 常规 |
| [`bio-bark-mimicry-001`](bio-bark-mimicry-001/) | [狗叫还是鹦鹉学狗叫？](bio-bark-mimicry-001/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 48 s | 21.71–23.96 / 34.69–36.54 / 1.7–4.1 / 8.05–10.45 / 16.04–17.64 / 3.64–5.49 / 6.25–7.8 / 15.35–17.45 / 1.38–3.63 / 15.13–17.53 / 22.63–25.03 / 5.13–7.23 / 4.73–6.58 / 18.01–19.56 / 8.08–9.93 / 12.43–14.03 | [核验](bio-bark-mimicry-001/metadata.json) · 探索 |
| [`bio-bird-mixture-001`](bio-bird-mixture-001/) | [三路鸟鸣 · 1](bio-bird-mixture-001/instruction.md) | 掩蔽下的弱声<br>多声源追踪及关联<br>跨领域知识关联 | 纯音频 · 4.65 s | 0.55–5.2 · 3 轨 | [核验](bio-bird-mixture-001/metadata.json) · 常规 |
| [`bio-bird-mixture-002`](bio-bird-mixture-002/) | [三路鸟鸣 · 2](bio-bird-mixture-002/instruction.md) | 掩蔽下的弱声<br>多声源追踪及关联<br>跨领域知识关联 | 纯音频 · 4.65 s | 18.57–23.22 · 3 轨 | [核验](bio-bird-mixture-002/metadata.json) · 常规 |
| [`bio-bird-mixture-003`](bio-bird-mixture-003/) | [混在一起的鸟鸣](bio-bird-mixture-003/instruction.md) | 多声源追踪及关联<br>跨领域知识关联 | 纯音频 · 5.2 s | 0.63–4.97 / 6.63–10.97 / 18.63–22.97 · 3 轨 | [核验](bio-bird-mixture-003/metadata.json) · 常规 |
| [`bio-chopper-ingredient-001`](bio-chopper-ingredient-001/) | [料理机里的食材 · 甲](bio-chopper-ingredient-001/instruction.md) | 细小声学差异<br>掩蔽下的弱声<br>跨时间关联<br>规律与物理推断 | 纯音频 · 16 s | 7.8–23.8 | [核验](bio-chopper-ingredient-001/metadata.json) · 探索 |
| [`bio-chopper-ingredient-002`](bio-chopper-ingredient-002/) | [料理机里的食材 · 乙](bio-chopper-ingredient-002/instruction.md) | 细小声学差异<br>掩蔽下的弱声<br>跨时间关联<br>规律与物理推断 | 纯音频 · 16 s | 10.5–26.5 | [核验](bio-chopper-ingredient-002/metadata.json) · 探索 |
| [`bio-chopper-pair-001`](bio-chopper-pair-001/) | [按顺序辨认两次搅打的食材](bio-chopper-pair-001/instruction.md) | 细小声学差异<br>掩蔽下的弱声<br>跨时间关联<br>规律与物理推断 | 纯音频 · 43 s | 8.7–34.7 / 4.4–20.4 | [核验](bio-chopper-pair-001/metadata.json) · 探索 |
| [`bio-food-prep-001`](bio-food-prep-001/) | [案板上的连续声](bio-food-prep-001/instruction.md) | 跨领域知识关联<br>行为过程重建 | 纯音频 · 8 s | 19.9–27.9 | [核验](bio-food-prep-001/metadata.json) · 探索 |
| [`bio-food-prep-002`](bio-food-prep-002/) | [食材的最终形状](bio-food-prep-002/instruction.md) | 跨时间关联<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 81.65 s | 0.15–81.8 | [核验](bio-food-prep-002/metadata.json) · 常规 |
| [`bio-food-prep-006`](bio-food-prep-006/) | [砧板上的两种蔬菜](bio-food-prep-006/instruction.md) | 跨时间关联<br>跨领域知识关联 | 音频与静态图片 · 11.64 s | 101.12–106.94 / 186.93–192.75 | [核验](bio-food-prep-006/metadata.json) · 探索 |
| [`bio-frog-chorus-001`](bio-frog-chorus-001/) | [蛙群中的那一只](bio-frog-chorus-001/instruction.md) | 掩蔽下的弱声<br>跨时间关联<br>多声源追踪及关联<br>行为过程重建 | 全程音视频 · 19 s | 音频 0.28–19.28<br>画面 0.283–19.283 | [核验](bio-frog-chorus-001/metadata.json) · 探索 |
| [`bio-mosquito-flight-001`](bio-mosquito-flight-001/) | [听飞行声辨蚊子雌雄 1](bio-mosquito-flight-001/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 4.6 s | 0.176009–0.396009 / 0.146009–0.366009 / 0.063991–0.283991 / 0.191995–0.411995 / 0.101995–0.321995 / 0.246009–0.466009 | [核验](bio-mosquito-flight-001/metadata.json) · 探索 |
| [`bio-mosquito-flight-002`](bio-mosquito-flight-002/) | [听飞行声辨蚊子雌雄 2](bio-mosquito-flight-002/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 4.6 s | 0.18–0.4 / 0.24–0.46 / 0.143991–0.363991 / 0.086009–0.306009 / 0.343991–0.563991 / 0.276009–0.496009 | [核验](bio-mosquito-flight-002/metadata.json) · 探索 |
| [`bio-watermelon-ripeness-001`](bio-watermelon-ripeness-001/) | [听声选瓜，哪几颗熟了？](bio-watermelon-ripeness-001/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断<br>跨领域知识关联 | 全程音视频 · 39.6 s | 14.768–15.368 / 5.148–5.748 / 95.41–96.01 / 48.056–48.656 / 12.422–13.022 / 32.504–33.104 / 32.868–33.468 / 30.382–30.982 | [核验](bio-watermelon-ripeness-001/metadata.json) · 探索 |

<a id="ind"></a>
### 工业制造 · 18 题

机械运行与维修、装配、生产工序和缺陷检测。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`ind-banknote-count-001`](ind-banknote-count-001/) | [机器完整点了多少张](ind-banknote-count-001/instruction.md) | 极短瞬态<br>细小时序差异<br>密集事件注意与处理 | 纯音频 · 6.025 s | 0–6.025 | [核验](ind-banknote-count-001/metadata.json) · 常规 |
| [`ind-component-detachment-001`](ind-component-detachment-001/) | [根据运转声预判一秒内大件脱落](ind-component-detachment-001/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 纯音频 · 35.5 s | A 17–21<br>B 16.5–20.5<br>C 50.8–54.8<br>D 67.3–71.3<br>E 15.8–19.8<br>F 16–20<br>G 45–49<br>H 14–18 | [核验](ind-component-detachment-001/metadata.json) · 探索 |
| [`ind-engine-fault-001`](ind-engine-fault-001/) | [发动机舱的重敲声](ind-engine-fault-001/instruction.md) | 细小时序差异<br>细小声学差异<br>规律与物理推断<br>跨领域知识关联 | 纯音频 · 15 s | 21–36 | [核验](ind-engine-fault-001/metadata.json) · 探索 |
| [`ind-engine-fault-003`](ind-engine-fault-003/) | [发动机前部的异响](ind-engine-fault-003/instruction.md) | 细小声学差异<br>规律与物理推断<br>跨领域知识关联 | 音频与静态图片 · 9 s | 9–18 | [核验](ind-engine-fault-003/metadata.json) · 探索 |
| [`ind-engine-fault-005`](ind-engine-fault-005/) | [发动机维修前后](ind-engine-fault-005/instruction.md) | 细小声学差异<br>规律与物理推断<br>跨领域知识关联 | 纯音频 · 14 s | 49–56 / 10–17 | [核验](ind-engine-fault-005/metadata.json) · 常规 |
| [`ind-gear-teeth-001`](ind-gear-teeth-001/) | [一对啮合的齿轮](ind-gear-teeth-001/instruction.md) | 细小时序差异<br>细小声学差异<br>规律与物理推断 | 纯音频 · 6.35 s | 4.6–10.95 | [核验](ind-gear-teeth-001/metadata.json) · 探索 |
| [`ind-ignition-time-001`](ind-ignition-time-001/) | [从带转到连续燃烧](ind-ignition-time-001/instruction.md) | 极短瞬态<br>跨时间关联<br>规律与物理推断<br>行为过程重建 | 音频与开头画面 · 9.7 s<br>画面 2.8 s | 7–16.7 | [核验](ind-ignition-time-001/metadata.json) · 常规 |
| [`ind-sewing-layers-001`](ind-sewing-layers-001/) | [针脚下的布料](ind-sewing-layers-001/instruction.md) | 细小声学差异<br>规律与物理推断 | 纯音频 · 4.9 s | 106.35–111.25 | [核验](ind-sewing-layers-001/metadata.json) · 探索 |
| [`ind-sewing-layers-002`](ind-sewing-layers-002/) | [缝纫机下的布料层数 · 甲](ind-sewing-layers-002/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 纯音频 · 9 s | 11.6–20.6 | [核验](ind-sewing-layers-002/metadata.json) · 探索 |
| [`ind-sewing-layers-003`](ind-sewing-layers-003/) | [缝纫机下的布料层数 · 乙](ind-sewing-layers-003/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 纯音频 · 9 s | 14.1–23.1 | [核验](ind-sewing-layers-003/metadata.json) · 探索 |
| [`ind-tap-map-001`](ind-tap-map-001/) | [敲击成像 · 还原隐藏图案（模拟）](ind-tap-map-001/instruction.md) | 细小声学差异<br>跨时间关联<br>空间环境重建 | 全程音视频 · 51 s | 51 × 0.112 s · [逐击时间](ind-tap-map-001/tests/evidence/observations.json) | [核验](ind-tap-map-001/metadata.json) · 探索 |
| [`ind-tap-map-002`](ind-tap-map-002/) | [敲击成像 · 从 23 个实测位置推断全部 49 格](ind-tap-map-002/instruction.md) | 细小声学差异<br>跨时间关联<br>空间环境重建 | 全程音视频 · 25 s | 25 × 0.112 s · [逐击时间](ind-tap-map-002/tests/evidence/observations.json) | [核验](ind-tap-map-002/metadata.json) · 探索 |
| [`ind-tap-map-003`](ind-tap-map-003/) | [敲击成像 · 从 3 个实测位置推断全部 49 格](ind-tap-map-003/instruction.md) | 细小声学差异<br>跨时间关联<br>空间环境重建 | 全程音视频 · 5 s | 5 × 0.112 s · [逐击时间](ind-tap-map-003/tests/evidence/observations.json) | [核验](ind-tap-map-003/metadata.json) · 探索 |
| [`ind-tap-map-004`](ind-tap-map-004/) | [敲击成像 · 从 1 个实测位置推断全部 49 格](ind-tap-map-004/instruction.md) | 细小声学差异<br>跨时间关联<br>空间环境重建 | 全程音视频 · 3 s | 3 × 0.112 s · [逐击时间](ind-tap-map-004/tests/evidence/observations.json) | [核验](ind-tap-map-004/metadata.json) · 探索 |
| [`ind-vehicle-gear-001`](ind-vehicle-gear-001/) | [判断车辆档位 · 911 GT3](ind-vehicle-gear-001/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断<br>跨领域知识关联 | 全程音视频 · 24 s | 01 273–274.44<br>02 95.28–96.72<br>03 57.36–58.8<br>04 241.48–242.92<br>05 375.08–376.52<br>06 342.2–343.64<br>07 182.32–183.76<br>08 41.32–42.76<br>09 224.4–225.84<br>10 392.2–393.64<br>11 269.68–271.12<br>12 66.36–67.8 | [核验](ind-vehicle-gear-001/metadata.json) · 探索 |
| [`ind-vehicle-gear-004`](ind-vehicle-gear-004/) | [判断车辆档位 · 718 Cayman GT4 RS](ind-vehicle-gear-004/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断<br>跨领域知识关联 | 全程音视频 · 24 s | 01 272.56–274<br>02 417.48–418.92<br>03 150.16–151.6<br>04 197.44–198.88<br>05 288.36–289.8<br>06 92.12–93.56<br>07 332.92–334.36<br>08 340.08–341.52<br>09 275.2–276.64<br>10 154.28–155.72<br>11 5–6.44<br>12 373.8–375.24 | [核验](ind-vehicle-gear-004/metadata.json) · 探索 |
| [`ind-gear-motion-001`](ind-gear-motion-001/) | [齿轮运转与机械声 · 四部分联合判分](ind-gear-motion-001/instruction.md) | 细小时序差异<br>细小声学差异<br>跨时间关联<br>规律与物理推断 | 全程音视频 · 67 s | A1 250–260<br>A2 270–278<br>B 1–15<br>C1 41–47<br>C2 86–100<br>D 104–119 | [核验](ind-gear-motion-001/metadata.json) · 常规 |
| [`ind-train-impact-001`](ind-train-impact-001/) | [两列车的异响定位 · 两段联合判分](ind-train-impact-001/instruction.md) | 细小时序差异<br>跨时间关联<br>多声源追踪及关联<br>密集事件注意与处理<br>规律与物理推断 | 全程音视频 · 45.5 s | A 7.5–17<br>B 8.5–44.5 | [核验](ind-train-impact-001/metadata.json) · 探索 |

<a id="geo"></a>
### 建筑与地球科学 · 14 题

建筑声场、电梯与城市轨道交通、自然现象和地理环境。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`geo-lift-stops-001`](geo-lift-stops-001/) | [高速电梯的终点](geo-lift-stops-001/instruction.md) | 跨时间关联<br>规律与物理推断 | 纯音频 · 46.5 s | 51.6–98.1 | [核验](geo-lift-stops-001/metadata.json) · 探索 |
| [`geo-metro-identify-001`](geo-metro-identify-001/) | [起步录音里的列车](geo-metro-identify-001/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 12.2 s | 9.2–21.4 | [核验](geo-metro-identify-001/metadata.json) · 探索 |
| [`geo-metro-identify-002`](geo-metro-identify-002/) | [没有播报的行车声](geo-metro-identify-002/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 11.1 s | 11–22.1 | [核验](geo-metro-identify-002/metadata.json) · 探索 |
| [`geo-metro-identify-003`](geo-metro-identify-003/) | [接缝声里的列车](geo-metro-identify-003/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 9 s | 27–36 | [核验](geo-metro-identify-003/metadata.json) · 探索 |
| [`geo-metro-identify-004`](geo-metro-identify-004/) | [台北捷运的电机声](geo-metro-identify-004/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 8 s | 58–66 | [核验](geo-metro-identify-004/metadata.json) · 探索 |
| [`geo-sky-location-004`](geo-sky-location-004/) | [天空定位 · 湿地与邻近聚落](geo-sky-location-004/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联<br>空间环境重建 | 全程音视频 · 24 s | 21–29 / 12–20 / 13–21 | [核验](geo-sky-location-004/metadata.json) · 探索 |
| [`geo-sky-map-001`](geo-sky-map-001/) | [地图定位 · 滨水公园](geo-sky-map-001/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联<br>空间环境重建 | 全程音视频 · 24 s | 1–9 / 1–9 / 0–8 | [核验](geo-sky-map-001/metadata.json) · 探索 |
| [`geo-sky-map-002`](geo-sky-map-002/) | [地图定位 · 海滩](geo-sky-map-002/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联<br>空间环境重建 | 全程音视频 · 24 s | 38–46 / 4–12 / 2–10 | [核验](geo-sky-map-002/metadata.json) · 探索 |
| [`geo-sky-map-003`](geo-sky-map-003/) | [地图定位 · 湿地与沿岸保护地](geo-sky-map-003/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联<br>空间环境重建 | 全程音视频 · 24 s | 0–8 / 20–28 / 0.8–8.8 | [核验](geo-sky-map-003/metadata.json) · 探索 |
| [`geo-sky-map-004`](geo-sky-map-004/) | [地图定位 · 日出日落观景点](geo-sky-map-004/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联<br>空间环境重建 | 全程音视频 · 24 s | 10.7–18.7 / 4–12 / 599–607 | [核验](geo-sky-map-004/metadata.json) · 探索 |
| [`geo-soundscape-002`](geo-soundscape-002/) | [鸟声后面的城市底噪](geo-soundscape-002/instruction.md) | 跨领域知识关联<br>空间环境重建 | 纯音频 · 8 s | 16–24 | [核验](geo-soundscape-002/metadata.json) · 探索 |
| [`geo-soundscape-003`](geo-soundscape-003/) | [连续脚步旁的户外声](geo-soundscape-003/instruction.md) | 跨领域知识关联<br>空间环境重建 | 纯音频 · 8 s | 55–63 | [核验](geo-soundscape-003/metadata.json) · 探索 |
| [`geo-wind-direction-001`](geo-wind-direction-001/) | [木栈桥上的来风与跑向（W06）](geo-wind-direction-001/instruction.md) | 细小声学差异<br>规律与物理推断<br>跨领域知识关联<br>空间环境重建 | 全程音视频 · 6 s | 685–691 | [核验](geo-wind-direction-001/metadata.json) · 探索 |
| [`geo-wind-direction-002`](geo-wind-direction-002/) | [巴林桥面往返的跑向与低频声强（W02）](geo-wind-direction-002/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断<br>跨领域知识关联<br>空间环境重建 | 全程音视频 · 12.5 s | 1172–1178 / 426–432 | [核验](geo-wind-direction-002/metadata.json) · 探索 |

<a id="sport"></a>
### 竞技体育 · 11 题

运动项目、动作归属、轨迹与比赛结果。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`sport-badminton-contact-001`](sport-badminton-contact-001/) | [双打中的第一视角](sport-badminton-contact-001/instruction.md) | 细小空间差异<br>掩蔽下的弱声<br>多声源追踪及关联<br>密集事件注意与处理<br>行为过程重建 | 音频与开头画面 · 5.68 s<br>画面 1 s | 112–117.68 | [核验](sport-badminton-contact-001/metadata.json) · 常规 |
| [`sport-badminton-contact-002`](sport-badminton-contact-002/) | [男双发球后的回击](sport-badminton-contact-002/instruction.md) | 极短瞬态<br>细小声学差异<br>多声源追踪及关联<br>密集事件注意与处理<br>行为过程重建 | 纯音频 · 5.2 s | 0–5.2 | [核验](sport-badminton-contact-002/metadata.json) · 探索 |
| [`sport-basket-time-001`](sport-basket-time-001/) | [风声里的投篮](sport-basket-time-001/instruction.md) | 极短瞬态<br>细小时序差异<br>规律与物理推断 | 音频与开头画面 · 4.6 s<br>画面 1.6 s | 178.95–183.55 | [核验](sport-basket-time-001/metadata.json) · 探索 |
| [`sport-basketball-route-001`](sport-basketball-route-001/) | [完整的投篮过程](sport-basketball-route-001/instruction.md) | 跨时间关联<br>规律与物理推断<br>行为过程重建<br>空间环境重建 | 纯音频 · 5.68 s | 1.9–7.58 | [核验](sport-basketball-route-001/metadata.json) · 探索 |
| [`sport-billiards-motion-001`](sport-billiards-motion-001/) | [台球撞后的运动](sport-billiards-motion-001/instruction.md) | 极短瞬态<br>规律与物理推断 | 纯音频 · 0.44 s | 98.38–98.82 | [核验](sport-billiards-motion-001/metadata.json) · 探索 |
| [`sport-identify-003`](sport-identify-003/) | [水面上的节奏](sport-identify-003/instruction.md) | 跨领域知识关联 | 纯音频 · 8 s | 25–33 | [核验](sport-identify-003/metadata.json) · 探索 |
| [`sport-identify-006`](sport-identify-006/) | [跑道上的一瞬](sport-identify-006/instruction.md) | 跨领域知识关联 | 纯音频 · 4.8 s | 13–17.8 | [核验](sport-identify-006/metadata.json) · 探索 |
| [`sport-identify-013`](sport-identify-013/) | [场边的连续击球](sport-identify-013/instruction.md) | 跨领域知识关联 | 纯音频 · 20 s | 18–38 | [核验](sport-identify-013/metadata.json) · 探索 |
| [`sport-table-tennis-target-001`](sport-table-tennis-target-001/) | [击球声能否预测落点](sport-table-tennis-target-001/instruction.md) | 极短瞬态<br>规律与物理推断<br>空间环境重建 | 纯音频 · 0.055 s | 5.923–5.978 | [核验](sport-table-tennis-target-001/metadata.json) · 探索 |
| [`sport-skating-motion-002`](sport-skating-motion-002/) | [林间冰道上的连续动作](sport-skating-motion-002/instruction.md) | 细小空间差异<br>掩蔽下的弱声<br>跨时间关联<br>行为过程重建 | 音频与开头画面 · 25.5 s<br>画面 9.6 s | 0–25.5 | [核验](sport-skating-motion-002/metadata.json) · 探索 |
| [`sport-tt-corner-002`](sport-tt-corner-002/) | [曼岛 TT 车载录音中的弯道](sport-tt-corner-002/instruction.md) | 细小时序差异<br>跨时间关联<br>跨领域知识关联<br>空间环境重建 | 音频与静态图片 · 46 s | 38–84 | [核验](sport-tt-corner-002/metadata.json) · 探索 |

<a id="game"></a>
### 棋牌与魔术游艺 · 20 题

骰子、硬币游戏、桌游、机关与技巧挑战。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`game-cup-shot-001`](game-cup-shot-001/) | [小球离手之后](game-cup-shot-001/instruction.md) | 规律与物理推断 | 音频与开头画面 · 2.98 s<br>画面 2.13333 s | 17–19.98 | [核验](game-cup-shot-001/metadata.json) · 探索 |
| [`game-dice-compare-001`](game-dice-compare-001/) | [两次倒出的骰子](game-dice-compare-001/instruction.md) | 细小时序差异<br>密集事件注意与处理 | 纯音频 · 2.4 s | 11.22–12.42 / 14.18–15.38 | [核验](game-dice-compare-001/metadata.json) · 探索 |
| [`game-dice-count-001`](game-dice-count-001/) | [摇盅里的数量](game-dice-count-001/instruction.md) | 多声源追踪及关联<br>密集事件注意与处理 | 纯音频 · 9.38 s | 211.8–221.18 | [核验](game-dice-count-001/metadata.json) · 探索 |
| [`game-dice-count-002`](game-dice-count-002/) | [摇动中的骰子](game-dice-count-002/instruction.md) | 多声源追踪及关联<br>密集事件注意与处理 | 纯音频 · 4.28 s | 3–7.28 | [核验](game-dice-count-002/metadata.json) · 探索 |
| [`game-dice-face-004`](game-dice-face-004/) | [揭盅时的点数](game-dice-face-004/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 纯音频 · 12.865 s | 0–12.865 | [核验](game-dice-face-004/metadata.json) · 探索 |
| [`game-dice-face-014`](game-dice-face-014/) | [盖盅前的四颗骰子](game-dice-face-014/instruction.md) | 细小声学差异<br>规律与物理推断 | 全程音视频 · 10.234 s | 1.243354–11.477333 | [核验](game-dice-face-014/metadata.json) · 探索 |
| [`game-dice-face-015`](game-dice-face-015/) | [盖盅前的白骰与蓝骰](game-dice-face-015/instruction.md) | 细小声学差异<br>规律与物理推断 | 全程音视频 · 10.0042 s | 0.897146–10.901333 | [核验](game-dice-face-015/metadata.json) · 探索 |
| [`game-dice-face-016`](game-dice-face-016/) | [盖盅前的单颗骰子](game-dice-face-016/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 全程音视频 · 8.7154 s | 6.324646–15.04 | [核验](game-dice-face-016/metadata.json) · 探索 |
| [`game-dice-material-face-001`](game-dice-material-face-001/) | [不同材质的那颗骰子](game-dice-material-face-001/instruction.md) | 细小声学差异<br>多声源追踪及关联 | 纯音频 · 10.9013 s | 0–10.9013 | [核验](game-dice-material-face-001/metadata.json) · 探索 |
| [`game-dice-material-face-002`](game-dice-material-face-002/) | [其余骰子的点数](game-dice-material-face-002/instruction.md) | 细小声学差异<br>多声源追踪及关联 | 纯音频 · 10.9013 s | 0–10.9013 | [核验](game-dice-material-face-002/metadata.json) · 探索 |
| [`game-domino-branches-001`](game-domino-branches-001/) | [分出了几条支路](game-domino-branches-001/instruction.md) | 细小空间差异<br>多声源追踪及关联<br>密集事件注意与处理<br>空间环境重建 | 纯音频 · 5.99467 s | 0–5.99467 | [核验](game-domino-branches-001/metadata.json) · 探索 |
| [`game-domino-finish-001`](game-domino-finish-001/) | [两排骨牌的终点](game-domino-finish-001/instruction.md) | 跨时间关联<br>规律与物理推断 | 音频与静态图片 · 0.27 s | 2.32–2.59 | [核验](game-domino-finish-001/metadata.json) · 探索 |
| [`game-domino-finish-003`](game-domino-finish-003/) | [哪条支路先倒完](game-domino-finish-003/instruction.md) | 极短瞬态<br>细小空间差异<br>细小时序差异<br>跨时间关联<br>多声源追踪及关联<br>行为过程重建<br>空间环境重建 | 纯音频 · 5.99467 s | 0–5.99467 | [核验](game-domino-finish-003/metadata.json) · 探索 |
| [`game-domino-row-count-001`](game-domino-row-count-001/) | [每条支路有多少块](game-domino-row-count-001/instruction.md) | 细小空间差异<br>细小时序差异<br>多声源追踪及关联<br>密集事件注意与处理<br>空间环境重建 | 纯音频 · 5.99467 s | 0–5.99467 | [核验](game-domino-row-count-001/metadata.json) · 探索 |
| [`game-marble-bell-001`](game-marble-bell-001/) | [木球的第一个弯](game-marble-bell-001/instruction.md) | 跨时间关联<br>规律与物理推断<br>行为过程重建 | 音频与开头画面 · 6.4 s<br>画面 2.8 s | 15–21.4 | [核验](game-marble-bell-001/metadata.json) · 常规 |
| [`game-maze-route-001`](game-maze-route-001/) | [听钢珠复原木盒迷宫](game-maze-route-001/instruction.md) | 细小空间差异<br>细小时序差异<br>跨时间关联<br>规律与物理推断<br>空间环境重建 | 纯音频 · 150.094 s | 0–150.094 | [核验](game-maze-route-001/metadata.json) · 探索 |
| [`game-maze-sweeps-001`](game-maze-sweeps-001/) | [钢珠没入孔中一半的时刻](game-maze-sweeps-001/instruction.md) | 细小时序差异<br>规律与物理推断 | 全程音视频 · 9.783 s | 0.966–10.749 | [核验](game-maze-sweeps-001/metadata.json) · 探索 |
| [`game-roulette-001`](game-roulette-001/) | [轮盘三连猜 · 1](game-roulette-001/instruction.md) | 细小空间差异<br>跨时间关联<br>规律与物理推断<br>空间环境重建 | 音频与遮挡视频 · 30 s | 20.6–30.6 / 54.3–64.3 / 84.25–94.25 | [核验](game-roulette-001/metadata.json) · 探索 |
| [`game-roulette-002`](game-roulette-002/) | [轮盘三连猜 · 2](game-roulette-002/instruction.md) | 细小空间差异<br>跨时间关联<br>规律与物理推断<br>空间环境重建 | 音频与遮挡视频 · 30 s | 115–125 / 145–155 / 171.2–181.2 | [核验](game-roulette-002/metadata.json) · 探索 |
| [`game-tabletop-identify-001`](game-tabletop-identify-001/) | [球台上的短响](game-tabletop-identify-001/instruction.md) | 跨领域知识关联 | 纯音频 · 4.3 s | 0.1–4.4 | [核验](game-tabletop-identify-001/metadata.json) · 探索 |

<a id="music"></a>
### 音乐与声学 · 9 题

音高、乐谱、乐器、节奏与声像。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`music-missing-performer-001`](music-missing-performer-001/) | [谁在真正演奏？五段合奏中的缺失声部](music-missing-performer-001/instruction.md) | 细小时序差异<br>跨时间关联<br>多声源追踪及关联<br>跨领域知识关联 | 全程音视频 · 48.582 s | 01 (12) 15.849–24.391 / (08) 15.645–23.811<br>02 33.267–43.277<br>03 16.016–25.025<br>04 79.012–88.021<br>05 26.260–36.270 | [核验](music-missing-performer-001/metadata.json) · 常规 |
| [`music-score-deviation-001`](music-score-deviation-001/) | [对照乐谱找错音和漏音 · 1](music-score-deviation-001/instruction.md) | 掩蔽下的弱声<br>跨时间关联<br>多声源追踪及关联<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 4 s | 3–7 · 4 轨 | [核验](music-score-deviation-001/metadata.json) · 常规 |
| [`music-sustain-pedal-002`](music-sustain-pedal-002/) | [起音中的踏板信息](music-sustain-pedal-002/instruction.md) | 极短瞬态<br>细小声学差异<br>规律与物理推断 | 纯音频 · 0.874 s | 5.041–5.193 / 33.317–33.469 | [核验](music-sustain-pedal-002/metadata.json) · 探索 |
| [`music-tap-dance-001`](music-tap-dance-001/) | [硬底舞鞋](music-tap-dance-001/instruction.md) | 细小时序差异<br>多声源追踪及关联<br>密集事件注意与处理 | 纯音频 · 11 s | 9.0–20.0 | [核验](music-tap-dance-001/metadata.json) · 探索 |
| [`music-nonet-seating-001`](music-nonet-seating-001/) | [混合九重奏中的乐器位置](music-nonet-seating-001/instruction.md) | 细小空间差异<br>多声源追踪及关联<br>跨领域知识关联<br>空间环境重建 | 音频与静态图片 · 30 s | 1820–1850 | [核验](music-nonet-seating-001/metadata.json) · 探索 |
| [`music-wind-seating-001`](music-wind-seating-001/) | [管乐九重奏中的乐器位置](music-wind-seating-001/instruction.md) | 细小空间差异<br>多声源追踪及关联<br>跨领域知识关联<br>空间环境重建 | 音频与静态图片 · 80 s | 2960–3040 | [核验](music-wind-seating-001/metadata.json) · 探索 |
| [`music-voice-stealing-001`](music-voice-stealing-001/) | [按下第五个键时哪个音被截断？](music-voice-stealing-001/instruction.md) | 跨时间关联<br>多声源追踪及关联<br>跨领域知识关联 | 纯音频 · 15 s | 合成试音 | [核验](music-voice-stealing-001/metadata.json) · 探索 |
| [`music-compressor-change-001`](music-compressor-change-001/) | [混音师调整了压缩器的哪个参数？](music-compressor-change-001/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 24 s | 合成试音 | [核验](music-compressor-change-001/metadata.json) · 探索 |
| [`music-envelope-retrigger-001`](music-envelope-retrigger-001/) | [合成器演奏中哪些按键有重叠？](music-envelope-retrigger-001/instruction.md) | 细小时序差异<br>细小声学差异<br>跨时间关联<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 10 s | 合成试音 | [核验](music-envelope-retrigger-001/metadata.json) · 探索 |

<a id="comm"></a>
### 语言与人机交互 · 12 题

语音、文字、输入设备与操作内容。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`comm-braille-input-001`](comm-braille-input-001/) | [连续盲文听写](comm-braille-input-001/instruction.md) | 极短瞬态<br>细小时序差异<br>跨时间关联<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 6.33 s | 342.56–348.89 | [核验](comm-braille-input-001/metadata.json) · 探索 |
| [`comm-dialect-quote-001`](comm-dialect-quote-001/) | [两种说法里的同一个报价](comm-dialect-quote-001/instruction.md) | 跨领域知识关联 | 纯音频 · 4.2 s | 60.08–62.08 / 47.6–49.8 | [核验](comm-dialect-quote-001/metadata.json) · 探索 |
| [`comm-handwriting-001`](comm-handwriting-001/) | [铅笔与方格纸](comm-handwriting-001/instruction.md) | 细小时序差异<br>细小声学差异<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 30.05 s | 6.85–36.9 | [核验](comm-handwriting-001/metadata.json) · 探索 |
| [`comm-handwriting-002`](comm-handwriting-002/) | [笔尖写下的书名](comm-handwriting-002/instruction.md) | 细小时序差异<br>细小声学差异<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 8.97 s | 42.16–51.13 | [核验](comm-handwriting-002/metadata.json) · 探索 |
| [`comm-handwriting-004`](comm-handwriting-004/) | [一句话末尾的图形](comm-handwriting-004/instruction.md) | 细小时序差异<br>细小声学差异<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 6.94 s | 21.08–28.02 | [核验](comm-handwriting-004/metadata.json) · 探索 |
| [`comm-keyboard-text-001`](comm-keyboard-text-001/) | [键盘上的一行字](comm-keyboard-text-001/instruction.md) | 极短瞬态<br>细小时序差异<br>细小声学差异<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 2.24 s | 4.18–6.42 | [核验](comm-keyboard-text-001/metadata.json) · 探索 |
| [`comm-keyboard-text-002`](comm-keyboard-text-002/) | [四个键组成哪个英文单词](comm-keyboard-text-002/instruction.md) | 极短瞬态<br>细小声学差异<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 0.28 s | 1.015–1.085 / 1.165–1.235 / 1.295–1.365 / 1.525–1.595 | [核验](comm-keyboard-text-002/metadata.json) · 探索 |
| [`comm-keyboard-text-003`](comm-keyboard-text-003/) | [两把键盘同时打字](comm-keyboard-text-003/instruction.md) | 极短瞬态<br>细小时序差异<br>细小声学差异<br>多声源追踪及关联<br>跨领域知识关联<br>行为过程重建 | 纯音频 · 2.297 s | 1.19–3.487 · 2 轨 | [核验](comm-keyboard-text-003/metadata.json) · 探索 |
| [`comm-rotary-dial-001`](comm-rotary-dial-001/) | [旋转拨号盘](comm-rotary-dial-001/instruction.md) | 细小时序差异<br>密集事件注意与处理<br>跨领域知识关联<br>行为过程重建 | 音频与开头画面 · 20.08 s<br>画面 2.5 s | 0.4–20.48 | [核验](comm-rotary-dial-001/metadata.json) · 常规 |
| [`comm-scroll-divider-001`](comm-scroll-divider-001/) | [滚轮与跨页时刻](comm-scroll-divider-001/instruction.md) | 细小时序差异<br>跨时间关联<br>密集事件注意与处理<br>规律与物理推断 | 全程音视频 · 3.167 s | 1.983–5.15 | [核验](comm-scroll-divider-001/metadata.json) · 探索 |
| [`comm-speaker-handoff-001`](comm-speaker-handoff-001/) | [跟踪两场抢答赛中第一轮在左侧的选手](comm-speaker-handoff-001/instruction.md) | 跨时间关联<br>多声源追踪及关联<br>空间环境重建 | 纯音频 · 17 s | 受控混音 | [核验](comm-speaker-handoff-001/metadata.json) · 探索 |
| [`comm-meeting-overlap-001`](comm-meeting-overlap-001/) | [重叠的词分别是谁说的，哪个先开始？](comm-meeting-overlap-001/instruction.md) | 细小时序差异<br>掩蔽下的弱声<br>跨时间关联<br>多声源追踪及关联 | 纯音频 · 34 s | 真实会议 | [核验](comm-meeting-overlap-001/metadata.json) · 探索 |

<a id="forensics"></a>
### 安全取证与鉴真 · 13 题

危险事件预判、录音缺失、剪辑痕迹、真伪与事件重建。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`forensics-box-cushioning-001`](forensics-box-cushioning-001/) | [Which box has enough protective cushioning? · 1](forensics-box-cushioning-001/instruction.md) | 细小空间差异<br>细小声学差异<br>多声源追踪及关联<br>规律与物理推断 | 全程音视频 · 6 s | 1.201–2.201 / 1.053–2.053 / 1.701–2.701 / 1.104–2.104 | [核验](forensics-box-cushioning-001/metadata.json) · 探索 |
| [`forensics-box-cushioning-002`](forensics-box-cushioning-002/) | [Which box has enough protective cushioning? · 2](forensics-box-cushioning-002/instruction.md) | 细小空间差异<br>细小声学差异<br>多声源追踪及关联<br>规律与物理推断 | 全程音视频 · 6 s | 3.163–4.163 / 4.899–5.899 / 4.258–5.258 / 6.574–7.574 | [核验](forensics-box-cushioning-002/metadata.json) · 探索 |
| [`forensics-fastener-looseness-001`](forensics-fastener-looseness-001/) | [哪颗车轮螺母被拧松了？](forensics-fastener-looseness-001/instruction.md) | 细小声学差异<br>规律与物理推断<br>行为过程重建 | 纯音频 · 2.36 s | 37.67–38.26 / 39.31–39.9 / 34.46–35.05 / 36.02–36.61 | [核验](forensics-fastener-looseness-001/metadata.json) · 常规 |
| [`forensics-iced-branch-002`](forensics-iced-branch-002/) | [粗枝折落后的三秒](forensics-iced-branch-002/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 纯音频 · 15.7 s | 2.65–18.35 | [核验](forensics-iced-branch-002/metadata.json) · 探索 |
| [`forensics-iced-branch-av-002`](forensics-iced-branch-av-002/) | [粗枝折落后的三秒（音视频版）](forensics-iced-branch-av-002/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 全程音视频 · 15.7 s | 2.65–18.35 | [核验](forensics-iced-branch-av-002/metadata.json) · 探索 |
| [`forensics-note-type-001`](forensics-note-type-001/) | [日元手工点钞 · 甲](forensics-note-type-001/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 4 s | 10.9–14.9 | [核验](forensics-note-type-001/metadata.json) · 探索 |
| [`forensics-tractor-fire-001`](forensics-tractor-fire-001/) | [牵引赛的两次加速](forensics-tractor-fire-001/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 纯音频 · 10.35 s | 6.1–11.1 / 12.652–17.652 | [核验](forensics-tractor-fire-001/metadata.json) · 探索 |
| [`forensics-tree-fall-001`](forensics-tree-fall-001/) | [林间录音](forensics-tree-fall-001/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 纯音频 · 3 s | 5.5–8.5 | [核验](forensics-tree-fall-001/metadata.json) · 探索 |
| [`forensics-tree-fall-002`](forensics-tree-fall-002/) | [林中的树干断裂声 · 乙](forensics-tree-fall-002/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 纯音频 · 3 s | 0.1–3.1 | [核验](forensics-tree-fall-002/metadata.json) · 探索 |
| [`forensics-tree-fall-av-002`](forensics-tree-fall-av-002/) | [林中的树干断裂声 · 乙（音视频版）](forensics-tree-fall-av-002/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 全程音视频 · 3 s | 0.1–3.1 | [核验](forensics-tree-fall-av-002/metadata.json) · 探索 |
| [`forensics-winch-cable-001`](forensics-winch-cable-001/) | [同一次拖救中的两段绞盘声](forensics-winch-cable-001/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断 | 纯音频 · 8.35 s | 74.62–78.62 / 58.05–62.05 | [核验](forensics-winch-cable-001/metadata.json) · 探索 |
| [`forensics-note-sequence-001`](forensics-note-sequence-001/) | [点钞中的仿制票 · 甲](forensics-note-sequence-001/instruction.md) | 细小声学差异<br>跨时间关联<br>密集事件注意与处理<br>跨领域知识关联 | 纯音频 · 8.34 s | 0–8.34 | [核验](forensics-note-sequence-001/metadata.json) · 探索 |
| [`forensics-note-sequence-002`](forensics-note-sequence-002/) | [点钞中的仿制票 · 乙](forensics-note-sequence-002/instruction.md) | 细小声学差异<br>跨时间关联<br>密集事件注意与处理<br>跨领域知识关联 | 纯音频 · 6.8 s | 0–6.8 | [核验](forensics-note-sequence-002/metadata.json) · 探索 |

<a id="daily"></a>
### 日常生活与行为 · 21 题

日用物品、家务活动、室内行为和多人协作。

| 任务 ID | 题目 | 能力标签 | 输入与时长 | 原片区间（秒） | 核验与题型 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [`daily-alarm-count-001`](daily-alarm-count-001/) | [同时响铃的峰值](daily-alarm-count-001/instruction.md) | 多声源追踪及关联<br>密集事件注意与处理 | 纯音频 · 18.31 s | 7 个声源 · 12 段叠加 | [核验](daily-alarm-count-001/metadata.json) · 常规 |
| [`daily-bag-count-001`](daily-bag-count-001/) | [胶皮袋中的铃铛](daily-bag-count-001/instruction.md) | 细小声学差异<br>密集事件注意与处理 | 纯音频 · 11.8 s | 0.2–12.0 | [核验](daily-bag-count-001/metadata.json) · 探索 |
| [`daily-grinder-load-001`](daily-grinder-load-001/) | [咖啡机研磨声里的豆量差异](daily-grinder-load-001/instruction.md) | 细小声学差异<br>掩蔽下的弱声 | 纯音频 · 16 s | 49–57 / 152–160 | [核验](daily-grinder-load-001/metadata.json) · 探索 |
| [`daily-jar-contents-001`](daily-jar-contents-001/) | [五罐齐摇 · 逐罐辨物](daily-jar-contents-001/instruction.md) | 细小声学差异<br>跨时间关联<br>多声源追踪及关联<br>规律与物理推断 | 全程音视频 · 5.92 s | 5 段单罐录音 · 2 轮五路混合 | [核验](daily-jar-contents-001/metadata.json) · 探索 |
| [`daily-jar-contents-002`](daily-jar-contents-002/) | [金框这一轮摇了哪五种物品？](daily-jar-contents-002/instruction.md) | 细小声学差异<br>多声源追踪及关联<br>规律与物理推断 | 全程音视频 · 8.88 s | 7 段单罐录音 · 3 轮五路混合 | [核验](daily-jar-contents-002/metadata.json) · 探索 |
| [`daily-keys-count-001`](daily-keys-count-001/) | [钥匙串](daily-keys-count-001/instruction.md) | 多声源追踪及关联<br>密集事件注意与处理 | 纯音频 · 9.35 s | 14.2–23.55 | [核验](daily-keys-count-001/metadata.json) · 探索 |
| [`daily-loading-crew-003`](daily-loading-crew-003/) | [从船边到岸上](daily-loading-crew-003/instruction.md) | 跨时间关联<br>多声源追踪及关联<br>行为过程重建<br>空间环境重建 | 音频与开头画面 · 13.7 s<br>画面 4.3 s | 403.5–417.2 | [核验](daily-loading-crew-003/metadata.json) · 探索 |
| [`daily-loading-crew-004`](daily-loading-crew-004/) | [车厢内外如何分工](daily-loading-crew-004/instruction.md) | 细小空间差异<br>跨时间关联<br>多声源追踪及关联<br>行为过程重建<br>空间环境重建 | 纯音频 · 18 s | 795.0–813.0 | [核验](daily-loading-crew-004/metadata.json) · 探索 |
| [`daily-loading-crew-005`](daily-loading-crew-005/) | [搬上皮卡的货物](daily-loading-crew-005/instruction.md) | 跨时间关联<br>多声源追踪及关联 | 纯音频 · 11.2 s | 127.5–138.7 | [核验](daily-loading-crew-005/metadata.json) · 探索 |
| [`daily-loading-crew-006`](daily-loading-crew-006/) | [短暂的装车现场](daily-loading-crew-006/instruction.md) | 细小时序差异<br>跨时间关联<br>多声源追踪及关联<br>行为过程重建 | 纯音频 · 6.9 s | 0.3–7.2 | [核验](daily-loading-crew-006/metadata.json) · 探索 |
| [`daily-paper-layers-001`](daily-paper-layers-001/) | [听剪切声数纸 · 甲](daily-paper-layers-001/instruction.md) | 极短瞬态<br>细小声学差异<br>规律与物理推断 | 纯音频 · 5.28 s | 12.68–13.72 / 15.03–15.97 / 21.18–22.26 / 23.38–24.85 | [核验](daily-paper-layers-001/metadata.json) · 探索 |
| [`daily-paper-layers-002`](daily-paper-layers-002/) | [听剪切声数纸 · 乙](daily-paper-layers-002/instruction.md) | 极短瞬态<br>细小声学差异<br>规律与物理推断 | 纯音频 · 6.46 s | 35.92–42.38 | [核验](daily-paper-layers-002/metadata.json) · 探索 |
| [`daily-paper-mix-001`](daily-paper-mix-001/) | [混入不同规格的纸](daily-paper-mix-001/instruction.md) | 细小声学差异<br>掩蔽下的弱声 | 纯音频 · 2.43 s | local-LP01 12.68–13.72 / local-LP02 18.86–19.9 | [核验](daily-paper-mix-001/metadata.json) · 探索 |
| [`daily-pencil-count-001`](daily-pencil-count-001/) | [桌上的铅笔](daily-pencil-count-001/instruction.md) | 多声源追踪及关联<br>密集事件注意与处理 | 纯音频 · 51 s | 395.6–446.6 | [核验](daily-pencil-count-001/metadata.json) · 探索 |
| [`daily-stairs-001`](daily-stairs-001/) | [两段楼梯脚步声](daily-stairs-001/instruction.md) | 细小空间差异<br>细小时序差异<br>规律与物理推断<br>行为过程重建 | 纯音频 · 6.85 s | 244.63–247.88 / 249.05–252.3 | [核验](daily-stairs-001/metadata.json) · 常规 |
| [`daily-staple-sheets-001`](daily-staple-sheets-001/) | [订书钉穿过几张纸](daily-staple-sheets-001/instruction.md) | 极短瞬态<br>细小声学差异<br>规律与物理推断 | 纯音频 · 1.43 s | 13.54–14.97 | [核验](daily-staple-sheets-001/metadata.json) · 探索 |
| [`daily-utensil-identify-001`](daily-utensil-identify-001/) | [敲击的工具](daily-utensil-identify-001/instruction.md) | 细小声学差异<br>跨领域知识关联 | 纯音频 · 9.8 s | 84.8–94.6 | [核验](daily-utensil-identify-001/metadata.json) · 常规 |
| [`daily-speaker-posture-001`](daily-speaker-posture-001/) | [听说话声辨坐姿与站姿](daily-speaker-posture-001/instruction.md) | 细小声学差异<br>跨时间关联<br>跨领域知识关联 | 纯音频 · 34.7 s | 1025.9–1030.6 / 1664.88–1669.58 / 1520.65–1525.35 / 1629.63–1634.33 / 1815.64–1820.34 / 1571.84–1576.54 | [核验](daily-speaker-posture-001/metadata.json) · 探索 |
| [`daily-walking-weight-001`](daily-walking-weight-001/) | [结合步态和脚步声估计两人体重 1](daily-walking-weight-001/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断<br>跨领域知识关联 | 全程音视频 · 14.9 s | A 0.1–8.2<br>B 0.1–6.9 | [核验](daily-walking-weight-001/metadata.json) · 探索 |
| [`daily-walking-weight-002`](daily-walking-weight-002/) | [结合步态和脚步声估计两人体重 2](daily-walking-weight-002/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断<br>跨领域知识关联 | 全程音视频 · 14.5 s | A 0.1–6.3<br>B 0.1–8.4 | [核验](daily-walking-weight-002/metadata.json) · 探索 |
| [`daily-walking-weight-003`](daily-walking-weight-003/) | [结合步态和脚步声估计两人体重 3](daily-walking-weight-003/instruction.md) | 细小声学差异<br>跨时间关联<br>规律与物理推断<br>跨领域知识关联 | 全程音视频 · 14.8 s | A 0.1–2.4<br>B 0.1–12.6 | [核验](daily-walking-weight-003/metadata.json) · 探索 |
