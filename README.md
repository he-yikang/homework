<div align="center">

# 🤖 人工智能概论 · 作业仓库

</div>

<div align="center">

![封面](banner.svg)

[![GitHub Pages](https://img.shields.io/website?url=https%3A%2F%2Fhe-yikang.github.io%2Fhomework%2F&label=GitHub%20Pages&up_message=online&down_message=offline&color=0a0a0f)](https://he-yikang.github.io/homework/)
[![Python](https://img.shields.io/badge/Python-3.15.2-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.15.0-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Last Commit](https://img.shields.io/github/last-commit/he-yikang/homework)](https://github.com/he-yikang/homework/commits/main)
[![Repo Size](https://img.shields.io/github/repo-size/he-yikang/homework)](https://github.com/he-yikang/homework)

</div>

<a id="info"></a>

<table>
<tr>
<td width="30%"><b>姓名 / 学号</b></td>
<td>何奕康 / 2662404058</td>
</tr>
<tr>
<td><b>班级</b></td>
<td>人工智能概论</td>
</tr>
<tr>
<td><b>GitHub 用户名</b></td>
<td>he-yikang</td>
</tr>
<tr>
<td><b>在线站点</b></td>
<td><a href="https://he-yikang.github.io/homework/">he-yikang.github.io/homework</a></td>
</tr>
</table>

<a id="preview"></a>

## 🌐 在线预览（GitHub Pages）

> 本仓库已开启 **GitHub Pages**。下面三个地址就是渲染后的"网页版"作业，**点开即看，无需下载**——这也是老师 / 同学审阅作业最方便的方式。

<table>
<tr>
<td width="33%" align="center">

🏠<br><br>
<b>首页导航</b><br>
<span>作业入口 · 站点说明</span><br><br>
<a href="https://he-yikang.github.io/homework/"><b>打开站点 →</b></a>

</td>
<td width="33%" align="center">

📘<br><br>
<b>第 1 次作业</b><br>
<span>GitHub 注册 + AI 编程作品</span><br><br>
<a href="https://he-yikang.github.io/homework/homework1.html"><b>打开作业 1 →</b></a>

</td>
<td width="33%" align="center">

📗<br><br>
<b>第 2 次作业</b><br>
<span>MLP 学习参数的实现和可视化</span><br><br>
<a href="https://he-yikang.github.io/homework/homework2.html"><b>打开作业 2 →</b></a>

</td>
</tr>
</table>

## 📑 目录

- [🌐 在线预览（GitHub Pages）](#preview)
- [📋 学生信息](#info)
- [第 1 次作业](#hw1)
- [第 2 次作业](#hw2)
- [第 3 次作业](#hw3)
- [📎 关于本仓库](#about)
- [🧪 实验室 1 · 幻方与质数互动实验室](#lab1)
- [🧪 实验室 2 · 实时神经网络训练台](#lab2)
- [🧭 扩展模块 · 创新交互](#enhance)
- [📖 课程教材与 51 章对照](#course)
- [🧪 实验室 3 · 星算诗台](#lab3)

---

<a id="hw1"></a>

## 第 1 次作业：GitHub 注册 + 环境搭建

### 1. 任务

注册 GitHub 账号，创建仓库，并完成 Git 和 GitHub Desktop 的安装配置，学会用 AI 工具辅助完成编程相关的任务。

### 2. 我做了什么

我使用 **TRAE** AI 助手协助完成了整个环境搭建过程，具体包括：

- 安装了 **Git for Windows** v2.55.0
- 下载并安装了 **GitHub Desktop** v3.6.6，还安装了汉化包
- 注册了 GitHub 账号，用户名是 he-yikang
- 配置了 Git 全局信息（用户名和邮箱）
- 生成了 SSH 密钥并添加到 GitHub，实现免密推送
- 创建了本仓库，上传了三张 AI 编程作品的截图

<div align="center">
<img src="06548be0-b719-4ff5-b755-e80633d22d00.png" width="80%" alt="Python生成N阶幻方 - WorkBuddy">
<p><i>作品一：WorkBuddy 生成 N 阶幻方程序</i></p>
</div>

<div align="center">
<img src="2480c9c1d343a7bb8d057bb967a9db6a.png" width="80%" alt="1000以内质数生成器 - DeepSeek Codex">
<p><i>作品二：DeepSeek Codex 生成质数程序</i></p>
</div>

<div align="center">
<img src="675f3edf-5fd1-4e8e-81bc-6f9f31e01587.png" width="80%" alt="GitHub环境配置完成 - TRAE">
<p><i>作品三：TRAE 完成 GitHub 全流程配置</i></p>
</div>

### 3. 卡在哪

**我一开始以为**注册 GitHub 很简单，直接打开网站就能注册。**实际是**因为网络原因，GitHub 的注册页面从国内 IP 访问会返回 403 错误，需要用 VPN 才能访问。而且就算开了 VPN，如果节点是 AWS 这种数据中心 IP，GitHub 也会封禁注册入口，防止批量注册机器人。

后来发现换成住宅 IP 节点就可以了，或者用 Google 账号关联注册也能绕过 IP 限制。这个问题我卡了挺久，一开始以为是浏览器的问题，清了缓存、换了浏览器都不行，**才发现**原来是 IP 被 GitHub 风控了。

还有一个坑：SSH 连接有时候会超时，**原因是** VPN 的 22 端口可能被限制，换成 HTTPS 方式克隆推送就没问题了。

### 4. 分工

| 谁做的 | 做了什么 |
|:--|:--|
| **AI (TRAE)** | 自动下载安装 Git、GitHub Desktop、生成 SSH 密钥、写 HTML 页面、提交推送代码 |
| **AI (WorkBuddy)** | 生成幻方 Python 代码，自动校验各阶幻和是否正确 |
| **AI (DeepSeek Codex)** | 生成 1000 以内质数的 Python 程序 |
| **我自己** | 安装 VPN 工具、注册 GitHub 账号（人机验证得手动过）、**核对**代码运行结果、**判断** SSH 连不上是网络问题不是配置问题、**改**了 README 让内容更完整 |

AI 帮我省了很多查教程、敲命令的时间，但账号注册的人机验证、还有判断问题出在哪，还是得我自己来。我负责整体方向和结果验证，AI 负责具体执行。

### 5. 收获

最大的**收获**就是：用 AI 工具真的能大幅提高效率，以前装个 Git 配置环境要查半天教程，现在 AI 直接帮你一条命令搞定。

但也**学到了**，AI 不是万能的，遇到网络问题、账号验证这种涉及人机交互的事情，还是得自己上手。**下次**遇到注册失败的情况，我会先想到可能是 IP 的问题，而不是一味地刷新页面。

另外我也**验证了**一个想法：AI 写代码的能力确实很强，幻方、质数这种经典算法题，它一次就能写对，而且还能自己写校验程序来验证结果。以后写作业可以先用 AI 出初稿，我自己再调整和检查。

---

<a id="hw2"></a>

## 第 2 次作业：MLP 学习参数的实现和可视化

### 1. 任务

在第一次作业搭建好的环境基础上，用 Python + PyTorch 搭建一个比之前更复杂的**深层 MLP（多层感知机）**，完整配置优化过程（优化器、学习率调度、正则化），并生成可视化项目；进一步做一份**“原版（2-2-1 XOR 玩具网络）vs 新版（深层 MLP）”**的对比报告，完整展示两边代码，并从多维度做可视化分析。

### 2. 我做了什么

我使用 **WorkBuddy** AI 助手协助完成了整个项目，具体包括：

- 在隔离的 Python 环境里安装了 **PyTorch（CPU 版）**，以及 **matplotlib**、**numpy** 两个做图和数据处理用的库
- 把第一次那个手写的 2-2-1 sigmoid XOR 网络，升级成一个**可配置的深层 MLP**：输入 2 → 128 → 64 → 32 → 输出 3，ReLU 激活，Dropout 0.1，Xavier 初始化，约 1 万个参数（原来只有 9 个）
- 把**优化过程**正规化：Adam 优化器（学习率 0.01，带 L2 正则）、StepLR 学习率调度（每 1500 轮衰减一半）、mini-batch（批大小 64）、交叉熵损失，训练 4000 轮
- 用**三类螺旋**合成数据训练，最终验证集准确率达到 **94.4%**
- 生成三张可视化图：训练曲线（损失 / 准确率 / 学习率）、决策边界、首层权重热力图，并自动拼成一个自包含的 HTML 报告
- 进一步写了**对比报告生成器**：重跑原版网络拿到逐 epoch 损失，复用新版训练逻辑，生成 4 张多维度对比图（架构、训练动态、决策边界、综合能力雷达），并把两边的**完整代码**都内联进报告

两次作业的网页版：<a href="homework1.html">第 1 次作业</a> ｜ <a href="homework2.html">第 2 次作业</a>

### 3. 卡在哪

**我一开始以为**脚本写完了直接就能跑。**实际是**一运行就报 `ModuleNotFoundError: No module named 'torch'`——原来我的 Python 环境里压根没装 PyTorch，根本不是代码写错，装上就好了。

还有一个坑：画图时 matplotlib 新版把 `plt.cm.get_cmap` 这个函数**移除了**，直接报 `AttributeError`，查了文档才换成 `matplotlib.colormaps.get_cmap`。

后来做对比报告时又踩到一个**隐蔽的坑**：原版网络里用了 `torch.set_default_dtype(float64)`，这是个**全局设置**，会“泄漏”污染后面新版的训练，导致新版权重和输入数据类型对不上报错。**原因是**全局 dtype 没复位，在新版训练前把它恢复成 `float32` 就解决了。

### 4. 分工

| 谁做的 | 做了什么 |
|:--|:--|
| **AI (WorkBuddy)** | 安装 PyTorch / matplotlib / numpy、写 MLP 模型与训练流程、生成可视化与对比报告、修 dtype 和 API 兼容的坑 |
| **我自己** | 确定作业方向（要更复杂 + 可视化 + 对比）、核对训练结果（val_acc 94.4%）、判断“跑不起来”是缺库不是代码错、检查对比图是否够直观 |

AI 把整套流程快速搭了出来，但缺库、API 变动、dtype 这类“环境 / 版本”上的坑，还是得我自己定位。

### 5. 收获

最大的**收获**就是真正跑通了一个从**数据 → 模型 → 优化 → 可视化 → 对比分析**的完整机器学习小项目，而不只是照抄一段 demo 代码。

但也**学到了**，环境隔离很重要（用 venv 装依赖不污染系统）；优化过程不是“选个 Adam 就完事”，学习率调度和正则化对收敛和泛化影响很大；可视化能帮你看清模型到底学到了什么——决策边界图上一眼就能看出网络把三类螺旋分开了。

另外我也**验证了**一个想法：玩具网络（9 个参数）和工程化的深层网络（1 万多个参数）解决问题能力的差距是**数量级**的；AI 能帮你把整套流程快速搭出来，但环境、版本这类坑还是得自己踩、自己定位。

---

<a id="hw3"></a>

## 第 3 次作业：人工智能应用 · 星算诗台

[在 GitHub Pages 上打开作业 3 →](https://he-yikang.github.io/homework/homework3.html)

进入第三篇「人工智能应用」。这一次把课堂上的**人工智能诗人**做深做成「**星算诗台**」：**一句话需求 → 一首诗**，而且这首诗要紧扣你写的主题、关键词与情感基调。

### 1. 任务

讲清「星算诗台」项目的工作原理，并逐一说明它用到了前两篇（教材第 1—20 章）的哪些人工智能基础知识；配套交互项目放在实验室 3。

### 2. 工作原理

- **需求 → 意象**：主题里的每个字先映射成一组意象（月/山/水/舟…），意象既是诗的语义骨架，也是去真实语料里挑句子的检索键。
- **从语料自动学主题**：不再只靠 12 个手定意象。**217.8 万句真实语料按「二字共现 + TF-IDF/lift」自动学出 1,577 个主题**（梅→梅花/寒梅/东篱、剑→宝剑/长剑/剑气、菊→采菊/黄菊/三径、登→登临/登高/登楼…），全部主题词都是数据学出来的，没有手写关键词表。多字主题按语料频次自动识别泛字并降权（「菊花」只取「菊」不取泛字「花」，避免写成桃花）；遇到词库外的新词（量子、区块链）则现场从全量语料再学。原先 149 个常见主题里有 82% 因无意象映射被随机补句，现在**生成诗 100% 至少一句命中真实学到的主题词**（`node tools/verify_theme.js`）。
- **真实语料重装**：从 **18.9 万首（189,467 首）**真实古诗词原文里提取 **237 万句**真实短句与一整套结构要素（意象、首尾字、韵、共现、题材标签、情感标注），再按诗体格律重新排列组合。**28 种诗体 / 5 大类**：中国古典诗 6 种、宋词小令 7 / 中调 8 / 长调 4、元曲 3（共 22 种词牌曲牌按真实字数格律）。
- **三重贴合**：主题与关键词、情感基调、诗体格律不是三选一，而是**在主题约束下挑最贴情绪的句子**——候选池只收命中主题意象的真实句，情感基调在这批句子里做择优；另加诗性加权（按字频判断一句更像不像诗）与**季节硬约束**：主题写「秋夜」绝不会出现「春」或「雪」，离线生成与 AI 实时生成两条路径都拦；5 主题 × 5 情感 × 24 种子 = 600 次回归，0 串季。
- **两种模式**：离线（断网可用、可复现）与 AI 实时（调用大语言模型按诗体与主题写诗，每次不同）；可切换横竖排版、下载诗稿、生成实验报告，并把作品收进**多本诗集**（命名/序言/导出打印成册/整库 JSON 备份）。
- **叙事情境诗会**（实验室 3 第 ② 区，对照 EMNLP 2026《From Poetry Parties to Poetry Critics》的 Honglou-Poem）：写诗不再只给一个关键词，而是同时给「人物口吻 + 叙事背景 + 眼前场景」三段上下文。内置黛玉/宝玉/宝钗/探春/李白/苏轼等口吻与诗会、送别、秋夜、雨后、登高、节令六类场景；背景文字参与意象抽取，离线用真实语料重装，AI 模式用结构化情境提示。作品生成后自动进入第 ③ 区主诗台，可直接复制或收藏，无需再点按钮。已从公开来源（人民日报客户端《〈红楼梦〉诗词合集》）逐字录入并学习《红楼梦》诗词 76 首（674 句），人物口吻的意象与用词由这些原文统计得出（`honglou_lib.js` / `tools/learn_honglou.js`）；仍未获得论文 Honglou-Poem 的 160 首标注集与蔡义江专家评点语料，人物口吻不等于论文的角色条件。
- **来源与赏析**（实验室 3 第 ④ 区）：按需加载 22,959 条「真实句 → 原诗」索引，逐句判定逐字引用、改 1 字化用、无古典出处，给出诗题 / 作者 / 朝代 / 原文链接；④ 只解析 ③ 主诗台当前这一首诗（② 生成后已自动进入③，不再提供②/③选择）；离线生成还带出处守卫：按同一口径每首诗至少 2 句「逐字引用或化用」，且不得整首都是逐字引用（见 prov_keys.js / tools/verify_prov.js）；赏析从题面主题词（从语料学到什么词、本诗命中哪些）、题材、意象频次、情感词、动态词、空间、时间、起承转合、相邻句对举、句尾字逐项展开，只摆证据不打分；其中情感词/动态词/空间/时间四类词库由 `tools/learn_dims.js` 从 217.8 万句语料学出（情感词=5 个情绪池 lift；动词=骨架 `{V}` 占位对齐；空间/时间=高频二字词+语素后缀），写入 `dims_library.js`。严格区分「文字接近」与「确有取法意图」，句尾字统计不作平水韵判定。
- **诗境推演台 · 反事实决策树**（实验室 3 第 ⑤ 区，**本作业的核心创新**）：现有开源诗歌系统（清华九歌、BiPro、各类 poetry LLM）都只交付**一首定稿**，用户看不到模型在每句放弃了什么、也无法参与。这里把生成摊开成一棵**可推演的树**：每句从 217.8 万句语料现算高分备选，点一下即换，右侧六维雷达（主题贴合 / 情感一致 / 意象密度 / 人事温度 / 章法位置 / 诗性语感）实时重算，并记下完整改写路径可逐步回放。应用层面不止于展示：**目标导向推敲**（选「情感更浓 / 人事更多 / 主题更紧…」系统逐句找最优替换，已达最优就不硬改）、**全局自动推敲**（按综合分优化整首，仍守无重字 / 地名 / 格律）、**定稿一键收入诗集**、**一键生成推演实验报告**（含初稿 / 每步六维变化 / 定稿 / 结论），真正能拿来写诗与交作业。六维是语料统计与规则的可解释指标，不是审美打分。

实测（6 主题 × 5 情感 × 14 次 = 420 组）：主题字命中率 **63.2%**、主题意象命中率 **99.1%**、情感命中率 **55.0%**（季节硬约束后的当前值；`tools/verify_season.js` 另做 600 次季节回归，0 串季）。推演台回归见 `tools/verify_cf.js`：5 主题决策树全展开、目标/全局推敲有替换且重字为 0、实验报告可生成。

### 3. 用到的前两篇知识

逐章对照见作业页「前两篇知识对照」表：意象是中间表示（第 15/16 章），格律是确定性规则（第 10 章），搭配规律来自数据（第 11 章），逐句生成对应语言模型推理（第 20 章），可复现种子呼应第 19 章。讲义第 30 章强调「押韵容易，写出意味难」，本站把难点落在两个应用模块上：EMNLP 2026 的 Honglou-Poem 说明上下文（人物/背景/场景）比关键词更能约束生成；两篇论文的评估侧（Poetry-Tree、Poet-4B）只作为设计依据写在说明里，本站已不再做诗歌评分或盲排。

实验室 3 把「规则 + 表示 + 学习」按需拼成一个能用的系统：第 30 章（人工智能诗人）↔ 本页第 ② 区叙事情境诗会的「上下文条件生成」；第 10 / 11 章（基于知识 / 基于学习）↔ 第 ① 区创作台与语料统计做择优——两条路在诗台里是叠加的，不是二选一。原先的对照教材、情感词库、意象速查、格律速查四个辅助面板已精简掉，把篇幅留给创作台、推演台这些真正能用的部分；完整章节对照见作业 3。

### 4. 收获与局限

最大体会是第三篇的「应用」没有引入全新原理，而是把前两篇的「规则 + 表示 + 学习」按需组合成一个能用的系统。也清楚实验室 3 是离线教学版——真实语料重装加确定性规则，规模远小于真实大模型；生成式 AI 的幻觉、偏见与版权问题（第 9 章）同样不能回避。已对照讲义第三篇逐条校对（第 30 章对应实验室 3 的作诗模块）。

---

<a id="about"></a>

## 📎 关于本仓库

| 项目 | 说明 |
|:--|:--|
| 技术栈 | Python 3.15.2 · PyTorch 2.15.0 (CPU) · matplotlib · numpy |
| 前端 | 原生 JavaScript，单文件无框架；实验室 3 内置 18.9 万首真实古诗词语料（`poem_lib.js` + `poem_full/` 17 个分片，约 135 MB），渐进式后台加载，断网可用 |
| 可视化 | 深色科技风 HTML 报告（图片内联，单文件自包含，可直接分享） |
| 部署 | GitHub Pages 自动从 `main` 分支构建，每次 push 即更新线上 |
| 协作工具 | WorkBuddy · DeepSeek Codex · TRAE |

---

<a id="lab1"></a>

## 🧪 实验室 1 · 幻方与质数互动实验室（可动手）

[在 GitHub Pages 上打开实验室 1 →](https://he-yikang.github.io/homework/lab1.html)

第 1 次作业里的两件 Python 作品，现在有了独立的一栏 `lab1.html`：网页里就能直接跑（纯 JavaScript 复现，作业 1 原文与截图保持不变）。

| 实验 | 能做什么 |
|:--|:--|
| 🔢 **幻方实验室** | 3\~25 阶任意拖动，自动切换**连续摆数法 / 双层对角交换法 / 斯特雷奇法**，逐格播放构造动画，实时校验每行、每列、两条对角线与幻和 `n(n²+1)/2`；「极限校验」真实生成并校验 3\~200 阶及 301 / 499 / **1000 阶**（100 万格），复现作品里那句 100% 校验通过；支持复制矩阵 |
| ⚡ **质数实验室** | 上限可调到 20000，四种算法任选（试除法 / 6k±1 / 埃氏筛 / 欧拉线性筛）；逐轮播放筛法划掉倍数的动画，网格悬停看最小因子；π(x) 累计曲线叠加 `x/ln x` 参考线；一键让四种算法同场计时比快慢；数字探针判断质数并给出质因数分解 |

默认上限 1000 时正好得到 **168 个质数**，与第 1 次作业原文一致。

---

<a id="lab2"></a>

## 🧪 实验室 2 · 实时神经网络训练台（可动手）

[在 GitHub Pages 上打开实验室 2 →](https://he-yikang.github.io/homework/lab2.html)

第 2 次作业的报告是训练过程的「逐帧回放」，而这一栏把 Playground 搬进了浏览器——不是播放录像，是现场训练：

| 你能做什么 | 具体交互 |
|:--|:--|
| 造数据 | 四类预设分布（三类螺旋 / 双月 / 同心环 / XOR），或直接在决策边界画布上按住鼠标画三类样本点 |
| 搭网络 | 隐藏层数、每层宽度、ReLU / Tanh / Sigmoid / Linear，参数量实时计算 |
| 调优化 | Adam / SGD、学习率、L2 正则、批大小、每帧轮数、目标轮数；空格播放暂停、单步、重置 |
| 看过程 | 64×64 网格逐点前向传播绘制决策边界热力图，loss / 准确率曲线每帧刷新，网络拓扑连线随权重变色变粗 |
| 探神经元 | 点击拓扑图任一隐藏层节点，查看它在整个输入空间的响应热力图（感受野）；鼠标悬停查看逐层激活与分类概率 |
| 做对比 | 一键让「2→2 玩具网络」与当前深层网络同场赛跑，双 loss 曲线直观看出模型容量差距 |
| 存结果 | 实验记录表对比多次配置、点击行载入配置、导出 JSON、复制可复现实验链接 |

技术上由 `lab2.html` 单文件内的原生 JavaScript 实现前向传播、Softmax 交叉熵、反向传播、梯度裁剪与 Adam / SGD 更新，**不依赖任何框架或服务器**，断网也能训练。

---

<a id="lab3"></a>

## 🧪 实验室 3 · 星算诗台（可动手）

[在 GitHub Pages 上打开实验室 3 →](https://he-yikang.github.io/homework/lab3.html)

把第 3 次作业的「星算诗台」搬进浏览器：输入一句话需求，现场生成一首紧扣主题与情感的诗。

| 你能做什么 | 具体交互 |
|:--|:--|
| 提需求 | 输入主题/关键词（自动匹配月/山/水/舟等意象），选情感基调（静/愁/喜/壮/幽） |
| 选诗体 | **28 种 / 5 大类**：中国古典诗 6 种，宋词小令 7 / 中调 8 / 长调 4、元曲 3（共 22 种词牌曲牌，按真实字数格律） |
| 排版 | 横排逐行 / 竖排传统（每句独立成列横向铺开），长词牌自动缩小字号避免溢出 |
| 存作品 | 复制或下载诗稿（.txt）、生成可打印的实验报告、收入多本诗集（命名/序言/导出成册/整库备份） |
| 可复现 | 所有选句决策由「主题 + 诗体 + 情感 + 序号」的哈希种子决定，同输入必得同诗 |
| 较真 | 叙事情境诗会（人物/背景/场景三段上下文，不拿单关键词敷衍）、逐句出处与赏析（逐字引用/化用/无出处分开标注，不把文字接近说成取法意图）、季节硬约束（指定季节绝不出其他季节景物） |

技术上由原生 JavaScript 实现意象解析、真实语料重装与各词牌格律排布，**不依赖任何框架、外部库或服务器**，断网可用。

**真实语料驱动**：作诗不再靠模板凑句，而是从 **18.9 万首（189,467 首）真实古诗词原文**中提取的 **237 万句单元**里做重装：

| 语料文件 | 体积 | 内容 |
|:--|:--|:--|
| `poem_lib.js` | ~800 KB | 精简要素库：按句长的句池、意象表、首尾字、韵部、共现矩阵、题材 / 情感标签、自由诗连接词与长句 |
| `poem_full/f2.js` ~ `f12.js` | ~38 MB | 11 个按句长（2~12 字）切分的分片，共 **217.8 万条真实短句** |
| `poem_full/m_*.js` | ~97 MB | 6 个结构要素分片：核心词表 / 位置 / 标签 / 图像 / 骨架 / 长句（54 万条） |
| `theme_library.js` | ~360 KB | 从 217.8 万句语料自动学出的 1,577 个主题及其特征词（TF-IDF/lift，无手写关键词），主题词库外输入现场再学 |

主题词库由 `tools/learn_themes.js` 从 `poem_full/` 全量语料学出（按句计词频 → 共现 → lift，候选也自动选出，无手写关键词），再经 `tools/apply_theme_learn.py` 幂等注入页面；重建顺序：`node --max-old-space-size=6144 tools/learn_themes.js && python tools/apply_theme_learn.py`。诗境推演台由 `tools/apply_counterfactual.py` 幂等注入（`python tools/apply_counterfactual.py`），零侵入——不修改任何原有生成或守卫函数；回归用 `node tools/verify_cf.js`。

加载方式是**渐进式**的：首屏只加载 `poem_lib.js` 保证秒开，全量 17 个分片在后台依次拉取，页面顶部「全量语料」状态行实时显示进度；全部就绪后自动用全量句库替换精简池，此后每次生成都基于真实语料重装、**每次结果都不同**。为避免堆砌感，生成时还会按字频给句子做「诗性」加权，并降权佛偈、官职等非诗性词。

**三重贴合**：生成的诗同时紧扣三件事——你写下的**主题与关键词**（主题里的字会直接进入选句，标题也取自主题）、你选的**情感基调**（从语料中挑与该情绪吻合的句子，诗题随之变化）、以及诗体的**格律**（每句字数、对仗与韵脚按所选诗体严格排布）。

三重贴合不是三选一，而是**在主题约束下挑最贴情绪的句子**：候选池只收命中主题意象的真实句，情感基调在这批句子里做择优；此外还从全量句池补一组命中「语料学出的主题词」的真实句，使词库外主题也不会被随机意象敷衍。其中「既含主题意象、又合当前情绪」的句子优先级最高。另有一道**季节硬约束**——主题写「秋夜」时，绝不会出现「春」或「雪」，也不会选进「春来江水绿如蓝」这类季节相冲的句子；离线与 AI 两条生成路径都拦，`tools/verify_season.js` 600 次回归 0 串季。

实测（6 个主题 × 5 种情感基调 × 14 次生成 = 420 组）：主题字命中率 **63.2%**、主题意象命中率 **99.1%**、情感命中率 **55.0%**（改造前分别为 50.4% / 95.0% / 47.7%；季节硬约束后意象命中率从 100% 微降到 99.1%，是不串季的正常代价）。生成权重与配额集中在一处 `TUNE` 配置里，可用 `tools/verify_tightness.js` 扫描调优（`node tools/verify_tightness.js --scan`）。

**题材无需手选**：原「题材」下拉栏已移除。系统改为依据主题自动推断《唐诗三百首》六大类（山水田园 / 赠别怀远 / 边塞出征 / 思妇宫怨 / 咏史怀古），推断结果**只用于补充意象与时空词，绝不覆盖你写的主题**——此前一旦选了题材，题材的固定意象就会盖掉你输入的关键词，导致诗题不对味。

---

> 三个实验室按 **1 → 2 → 3** 排序，网站顶部导航顺序为：作业 1 → 实验室 1 → 作业 2 → 实验室 2 → 作业 3 → 实验室 3。全站均支持 `Ctrl/⌘ + K` 站内搜索、章节直达与滚动进度条；旧地址 `lab.html` 会自动跳转到 `lab2.html`。

---

<a id="enhance"></a>

## 🧭 扩展模块 · 创新交互

[在 GitHub Pages 上打开知识地图 →](https://he-yikang.github.io/homework/atlas.html)

六个栏目（作业 1 → 实验室 1 → 作业 2 → 实验室 2 → 作业 3 → 实验室 3）的结构、顺序与正文**保持不变**；**🧭 知识地图** 已加入最顶部导航，位于「首页」与「作业 1」之间，作为全站总览入口。以下各项能力（课程坐标系 + 其余十项交互）作为「扩展层」挂在各页；左下角的 **✦ 扩展能力** 在任何一页都能打开总览，**▶ 带我看一遍** 会按全站顺序自动导览。

| 能力 | 落在哪里 | 你能做什么 |
|:--|:--|:--|
| 课程坐标系 · 教材 51 章 | [知识地图 · #course](https://he-yikang.github.io/homework/atlas.html#course) | 《人工智能通识》51 章逐章对照本站实践（含第三篇「人工智能应用」、第四篇「人工智能前沿」），可搜索、按篇筛选、标记已读，并直达讲义原文 |
| 梯度与优化显微镜 | [实验室 2 · #grad](https://he-yikang.github.io/homework/lab2.html#grad) | 在 loss 等高线上拖动初始点，并排看 SGD / Momentum / Adam 三条优化轨迹；采样逐层梯度范数；一键演示学习率过小停滞、合适收敛、过大发散 |
| 课程知识地图 | [知识地图 · #map](https://he-yikang.github.io/homework/atlas.html#map) | 把「确定性算法 → 复杂度 → 数据 → 模型容量 → 梯度下降 → 泛化」串成可点击概念图，节点直接跳到对应实验室的具体控件 |
| 跨页成就进度 | [首页 · #enh-achv](https://he-yikang.github.io/homework/#enh-achv) | 14 枚徽章与进度环，做实验自动解锁，进度存本机；把各页绑成一个可探索的整体 |
| 自动导览 | 任一页左下角 **▶ 带我看一遍** | 自动滚动、高亮当前模块、同步旁白字幕，按全站顺序讲完并跨页续播，可随时跳过 |
| 一键实验报告 | [实验室 2 · #report](https://he-yikang.github.io/homework/lab2.html#report) / [实验室 1 · #report](https://he-yikang.github.io/homework/lab1.html#report) | 把当前参数、曲线、决策边界与自动判读的结论排版成可打印的页面，或复制成 Markdown 贴进作业文档 |
| 挑战链接 | [实验室 2 · #challenge](https://he-yikang.github.io/homework/lab2.html#challenge) | 把自画数据集、目标准确率与参数上限打包成一个链接发给同学，达标解锁徽章并记录最少参数 / 最少轮数 |
| 3D 决策空间 | [实验室 2 · #space3d](https://he-yikang.github.io/homework/lab2.html#space3d) | 纯 Canvas 伪 3D：默认自动跟随训练并留下曲面快照，可回放收敛过程，也可拖动旋转、滚轮缩放，直观看到网络如何把输入平面「折」开 |
| 确定性 vs 学习 | [知识地图 · #timeline](https://he-yikang.github.io/homework/atlas.html#timeline) | 同一条可拖动时间轴并排播放幻方 / 筛法与神经网络收敛，标出共同点（迭代、收敛、误差）与分界（规则由人写 vs 规则从数据学） |
| 星算诗台 | [实验室 3](https://he-yikang.github.io/homework/lab3.html) | 输入一句话写诗，紧扣主题、关键词与情感基调；28 种诗体 / 5 大类、真实语料重装、离线可复现 |
| 叙事情境诗会 | [实验室 3 · #party](https://he-yikang.github.io/homework/lab3.html#party) | 按 EMNLP 2026 Honglou-Poem 的三段式上下文写诗：人物口吻 + 叙事背景 + 眼前场景，离线真实语料重装或 AI 情境写作 |
| 来源与赏析 | [实验室 3 · #provenance](https://he-yikang.github.io/homework/lab3.html#provenance) | 逐句查回原诗（逐字引用 / 改一字化用 / 无出处），并从题材、意象、情感词、章法、对举与句尾字逐项赏析 |
| **诗境推演台**（创新点） | [实验室 3 · #counterfactual](https://he-yikang.github.io/homework/lab3.html#counterfactual) | 开源诗歌系统只给定稿，这里摊开反事实决策树：逐句备选一键替换、六维雷达实时重算、目标导向/全局推敲、路径回放、定稿进诗集与一键实验报告 |
| 知识依赖图谱 | [知识地图 · #graph](https://he-yikang.github.io/homework/atlas.html#graph) | 按讲义真实知识依赖连线，第三篇分视觉、声音、语言、博弈与机器人、信息服务五条脉络，悬停看讲义依据 |

**网站 ↔ README 双向关联**：每个页面的「✦ 扩展能力」面板都列出与上表相同的 14 项，底部有「↗ 这些能力在 README 里也有完整说明与直达链接」直达本节；本表的每个链接都指向线上具体锚点；各页 `Ctrl/⌘ + K` 站内搜索也收录了全部扩展条目。全部能力由单文件内的原生 JavaScript / Canvas 实现，**不依赖任何框架、外部库或服务器**，断网可用。

> 结构与顺序仍是：作业 1 → 实验室 1 → 作业 2 → 实验室 2 → 作业 3 → 实验室 3；第一次作业原文、README 原有章节与作业正文的静态截图均未改动。

---

<a id="course"></a>

## 📖 课程教材与 51 章对照 · 课程坐标系

[在 GitHub Pages 上打开交互式章节地图 →](https://he-yikang.github.io/homework/atlas.html#course) · [↗ 打开课程讲义原站（人工智能概论 V12）](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/)

**课程**：人工智能概论　|　**教材**：《人工智能通识》 王东、马少平 著，清华大学出版社，2025 年 1 月，ISBN 9787302680147　|　**课程讲义**：人工智能概论 V12 · 概述、基础、应用与前沿（授课教师 朱梦尧 教授）

本站此前是四件并列的作业作品；这一节把课程教材的章节体系接进来，给每一章标出「本站哪里能动手」，让作业从孤立作品变成挂在课程脉络上的实践。灰色章表示属于课程概述 / 历史部分，本站没有对应实验，只提供讲义原文入口——不做牵强附会。讲义从 V8 的 20 章扩到 V9 的 36 章（新增第三篇「人工智能应用」21—36 章），V12 再新增第四篇「人工智能前沿」37—51 章（AI 与科学研究的交叉）。其中第 30 章「人工智能诗人」对应本站作业 3，其余章节（含第 24 章「AI 绘画大师」）本站暂无对应实验，同样只提供讲义原文入口。注意第四篇的讲义锚点为 `#v11-chapter-N`（前缀 `v11-`），与前三篇的 `#chapter-N` 不同，双链已按各自真实锚点拼接。

| 章 | 章节 | 本站对应实践 | 讲义原文 |
|:--|:--|:--|:--|
| 1 | 什么是人工智能 | [作业 1 · AI 编程工具实践](https://he-yikang.github.io/homework/homework1.html) | [↗ 第 1 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-1) |
| 2 | 人类智能 | 课程概述，本站无对应实验 | [↗ 第 2 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-2) |
| 3 | 人类的智能是如何产生的 | 课程概述，本站无对应实验 | [↗ 第 3 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-3) |
| 4 | 人工智能的起源 | 课程概述，本站无对应实验 | [↗ 第 4 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-4) |
| 5 | 图灵：人工智能之父 | 课程概述，本站无对应实验 | [↗ 第 5 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-5) |
| 6 | 达特茅斯会议 | 课程概述，本站无对应实验 | [↗ 第 6 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-6) |
| 7 | 人工智能的发展历程 | 课程概述，本站无对应实验 | [↗ 第 7 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-7) |
| 8 | 让人惊讶的 AI | [作业 1 · 与 Agent 协作的体会](https://he-yikang.github.io/homework/homework1.html) | [↗ 第 8 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-8) |
| 9 | 人工智能风险 | 课程概述，本站无对应实验 | [↗ 第 9 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-9) |
| 10 | 基于知识的人工智能 | [实验室 1 · 幻方构造](https://he-yikang.github.io/homework/lab1.html#magic) · [质数筛法](https://he-yikang.github.io/homework/lab1.html#prime) | [↗ 第 10 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-10) |
| 11 | 基于学习的人工智能 | [作业 2 · MLP 学习参数的实现和可视化](https://he-yikang.github.io/homework/homework2.html) · [实验室 2](https://he-yikang.github.io/homework/lab2.html) | [↗ 第 11 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-11) |
| 12 | 机器学习基本流程 | [实验室 2 · 数据 → 训练 → 验证](https://he-yikang.github.io/homework/lab2.html#boundary) | [↗ 第 12 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-12) |
| 13 | 学习方法 | [梯度显微镜 · SGD / Momentum / Adam](https://he-yikang.github.io/homework/lab2.html#grad) | [↗ 第 13 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-13) |
| 14 | 学习策略 | [学习率三态 · 过大发散 / 过小停滞](https://he-yikang.github.io/homework/lab2.html#grad) | [↗ 第 14 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-14) |
| 15 | 人工神经元网络 | [神经元探针与网络拓扑](https://he-yikang.github.io/homework/lab2.html#boundary) · [作业 2 架构对比](https://he-yikang.github.io/homework/homework2.html#arch) | [↗ 第 15 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-15) |
| 16 | 典型网络结构 | [作业 2 · 2→2 玩具网络 vs 深层 MLP](https://he-yikang.github.io/homework/homework2.html#arch) | [↗ 第 16 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-16) |
| 17 | 深度学习 | [作业 2 · 训练过程回放](https://he-yikang.github.io/homework/homework2.html#lab) | [↗ 第 17 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-17) |
| 18 | 深度学习前沿 | [3D 决策空间 · 可视化延伸](https://he-yikang.github.io/homework/lab2.html#space3d) | [↗ 第 18 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-18) |
| 19 | 深度学习面临的挑战 | [梯度消失 / 发散 / 过拟合](https://he-yikang.github.io/homework/lab2.html#grad) | [↗ 第 19 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-19) |
| 20 | 大模型时代 | [作业 1 · 对 Agent 的思考](https://he-yikang.github.io/homework/homework1.html) | [↗ 第 20 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-20) |
| 21 | 人脸识别 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 21 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-21) |
| 22 | 车牌识别 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 22 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-22) |
| 23 | AI美颜 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 23 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-23) |
| 24 | AI绘画大师 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 24 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-24) |
| 25 | AI鉴伪 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 25 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-25) |
| 26 | 语音识别 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 26 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-26) |
| 27 | 声纹识别 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 27 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-27) |
| 28 | 语音合成 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 28 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-28) |
| 29 | 机器作家 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 29 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-29) |
| 30 | 人工智能诗人 | 第三篇 · 人工智能应用，对应作业 3 · 诗人模块 | [↗ 第 30 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-30) |
| 31 | 机器翻译 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 31 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-31) |
| 32 | 围棋国手 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 32 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-32) |
| 33 | AI游戏 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 33 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-33) |
| 34 | 扫地机器人 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 34 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-34) |
| 35 | 搜索引擎 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 35 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-35) |
| 36 | 商品推荐 | 第三篇 · 人工智能应用，本站暂无对应实验 | [↗ 第 36 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#chapter-36) |
| 37 | 破解蛋白质结构之谜 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 37 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-37) |
| 38 | 重构材料微观三维结构 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 38 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-38) |
| 39 | 预测化学反应类别 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 39 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-39) |
| 40 | 生物拟态证据 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 40 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-40) |
| 41 | 听声辨位 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 41 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-41) |
| 42 | 公共卫生中的图像初筛 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 42 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-42) |
| 43 | 太空探索 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 43 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-43) |
| 44 | AI 谱曲 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 44 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-44) |
| 45 | 和数学家做朋友 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 45 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-45) |
| 46 | 机器做梦 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 46 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-46) |
| 47 | 天文学家的助手 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 47 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-47) |
| 48 | 人工智能与疫情数据解读 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 48 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-48) |
| 49 | 开发癌症疫苗 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 49 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-49) |
| 50 | AI 增强显微镜 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 50 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-50) |
| 51 | 走向未来 | 第四篇 · 人工智能前沿，本站暂无对应实验 | [↗ 第 51 章](https://zhumy.github.io/Introduction_to_Artificial_Intelligence/#v11-chapter-51) |

> 第 18 章那一行是**本站的可视化延伸**，不是教材内容，因此「讲义原文」列指向课程讲义第 18 章，站内链接指向 3D 决策空间；第 21—36 章属第三篇「人工智能应用 · 视觉理解与生成扩展篇」，章节名取自讲义原站，第 30 章对应作业 3；第 37—51 章属第四篇「人工智能前沿」，观察人工智能与科学研究的交叉，章节名取自讲义原站真实文本，双链使用第四篇专用锚点 `#v11-chapter-N`（与前三篇的 `#chapter-N` 不同，已按各自真实锚点拼接）；第 24 章及其余章节本站暂无对应实验。

**README ↔ 网站双向关联**：[交互式章节地图](https://he-yikang.github.io/homework/atlas.html#course) 支持搜索、按篇章筛选、只看有实验的章节、展开查看双链、勾选「已读」记录进度（存本机），并把教材章节标注在[知识地图](https://he-yikang.github.io/homework/atlas.html#map)的概念节点上；五页 `Ctrl/⌘ + K` 站内搜索、左下角 **✦ 扩展能力** 面板与自动导览也都收录了课程坐标系入口。课程讲义原文全部留在原站，本站只做链接与对照，不搬运教材内容。

**🕸 知识依赖图谱**：[图谱](https://he-yikang.github.io/homework/atlas.html#graph) 不按章号把 51 章串成一条线，而是按课程讲义 V12 里真实的知识依赖连线。第二篇从「基于知识 / 基于学习」两条路线，经机器学习基本流程、学习方法与学习策略，走到人工神经元网络、典型网络结构、深度学习与大模型；第三篇依讲义导语「沿着视觉、声音、语言、博弈、机器人与信息服务，观察人工智能怎样把前两篇介绍的模型与方法用于具体任务」分成五组；第四篇「人工智能前沿」依讲义原文里明确写出的交叉引用接到前三篇的技术上——如第 38 章原文「第 18 节的生成对抗网络中，生成器负责造样本」，第 39 章「第 29 节介绍过用上下文理解词语」接 BERT，第 47 章「第 22 节找车牌时，模型要把目标框出来」接目标检测、「回想第 41 节的时频图」接声音频谱，第 49 章「第 37 节谈到抗体能识别特定的分子部位」，第 51 章「第 19 节的对抗样本」与「第 45 节则给出一种互补思路」。每章挂在它实际用到的技术上，不臆造讲义未写的依赖。例如第 27 章讲义原文「与人脸识别相似，只是输入信号模式不同」，故由第 21 章人脸识别与第 18 章对象嵌入连入；第 33 章「从下棋到在动态世界中行动」承接第 32 章；第 34 章「Reality Gap：虚拟博弈与现实物理世界的鸿沟」承接第 33 章。紫色实线＝先修依赖，金色虚线＝主题引导或章间并列 / 对照，灰色点线＝第一篇概述的叙述顺序（非技术先修）；每条连线悬停显示讲义依据，悬停节点高亮其先修与后续，青色节点表示本站有对应实验。
