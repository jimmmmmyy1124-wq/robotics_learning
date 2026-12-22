# ARIS 第二阶段功能验收报告

2026-12-18 · Windows · 项目 ARIS_Research

**有条件通过。** 可以开始由人监督的公式推导、实验设计和单轮批判性评审。未验证完整科研流水线，不能据此放行真实复现、自动研究或论文投稿。模拟计划停在首轮评审后，等待人工确认。

## 验收结果

|检查项|结果|本轮证据与限制|
|---|---|---|
|清单与入口|88/88 有文件|[安装清单](.aris/installed-skills-codex.txt) 按 kind 分组，89 项含 1 个 support 目录 shared-references。逐项读取 SKILL.md 头部，名称与目录相符。|
|本会话实际识别|87/88|逐名抄录本轮 Available skills 中 r9 的 aris: 项，再用 Compare-Object 对照清单。仅缺 webrouter-search，无多余项。未操作桌面选择器。|
|单独刷新发现|88/88 启用|短时启动本地 codex app-server，针对项目执行 skills/list，forceReload=true。88 个名称与清单一致，scope 为 repo，disabled 与 errors 均为空，无重名。首次沙箱内 SQLite 初始化失败，获准后重试成功并退出。|
|异常解释|1 项未解决|webrouter-search 入口可读，刷新可见。本轮未调用它，无法确定会话缺项原因，也未证明当前会话已经补载。没有发现明确禁用或命名冲突。|
|核心技能|17/17 可发现，1/17 已执行|按 [verified.json](.aris/verified.json) 的 core 原序取样。16 项检查了入口及指令节选，外部依赖、权限、运行结果尚未验证。|
|全部技能|2 项成功，86 项尚未验证|Codex 按技能正文执行并写出产物。原生子智能体审查单列，不计入 research-review 或 auto-review-loop 的成功次数。|

## 两次实际调用

|技能|输入与执行过程|可复核输出|
|---|---|---|
|formula-derivation|固定任意实数 a、b，目标未改。a²−b² = a²−ab+ba−b² = a(a−b)+b(a−b) = (a+b)(a−b)。反向展开验证，含 a=±b。|[推导包](experiments/aris_stage2/DERIVATION_PACKAGE.md) 已回读，COHERENT AS STATED。|
|experiment-plan|用模拟问题生成假设、对照、指标、消融与失败条件。固定 30 帧预算，比较最近、均匀及分层保留。先核对真值、建立基线，再测试分层策略。风险在于模拟事件与特征的生成方式可能决定结果。|[计划](experiments/aris_stage2/refine-logs/EXPERIMENT_PLAN.md) 和 [跟踪表](experiments/aris_stage2/refine-logs/EXPERIMENT_TRACKER.md) 各自与时间戳副本 SHA-256 一致。5 项均为 TODO，无实验数据或性能结论。|

为隔离验收材料，以 [experiments/aris_stage2](experiments/aris_stage2/MANIFEST.md) 为两项测试的输出根目录。模拟设定仅用于验收，不代表项目选题。

## 原生审稿与人工确认

|检查项|实测证据|
|---|---|
|调用|原生 spawn_agent，路径 /root/stage2_review，fork_turns=none，仅提供计划路径、评审标准与约束。|
|身份|子线程 01a28978-db55-7313-9799-76596d8e5809 的 session_meta 父线程指向本会话 01a28975-6792-7d61-be6e-02a4437fa445。两端 turn_context.model 均为 gpt-6.3-astra，effort 均为 medium。|
|路由差异|[reviewer.json](.aris/reviewer.json) 选择 codex。[历史路由](.aris/route.json) 为 gpt-6-astra / xhigh。本轮直接调用原生接口并继承主模型，未测试路由器自动选模。|
|独立性|review_independence: same-family，acceptance_status: provisional。上下文隔离，不具备跨模型验证效力。|
|规则读取|已读 [AGENTS.md](AGENTS.md) 用户维护区。两项测试由主执行者手动把关，审稿任务显式写入 AUTO_PROCEED=false、HUMAN_CHECKPOINT=true、AUTO_WRITE=false。|
|默认值冲突|research-pipeline 和 idea-discovery 默认 AUTO_PROCEED=true，research-pipeline 和 auto-review-loop 默认 HUMAN_CHECKPOINT=false。项目要求优先，后续须显式覆盖。未测试自动流程强制拦截。|
|运行状态|list_agents 先显示 running，后显示 completed 并返回审查意见。未使用外部审稿或自动回退。|

### 首轮审查意见摘要

|问题|审稿人指出的影响与建议|
|---|---|
|对照可能重复|每层等额 10 帧可能与全程均匀采样完全重合。需要明确采样索引和 B1、B2 配对比较。|
|指标混杂|Recall@5 同时受证据留存和排序影响。建议分报真值帧留存率和留存后的命中率。|
|复现条件不足|缺事件长度、特征噪声分布和 bootstrap 重采样次数。随机种子无法补足这些信息。|

**审稿建议暂缓放行。** 已停止，未改计划、未进入第二轮。未安装软件、修改安装配置、调用额外付费 API、启动 GPU 或开展真实复现。没有启动后台自动化。

## 逐项证据

下表省略 aris: 前缀。会话列取自本轮系统目录，刷新列来自独立进程。仅头部表示未审读工作流，节选表示已检查部分正文，均不计作执行。

### 17 个核心技能

|技能|文件|会话|刷新|指令读取|执行|核对内容|
|---|---|---|---|---|---|---|
|research-lit|有|是|启用|节选|尚未验证|选择检索来源|
|idea-discovery|有|是|启用|节选|尚未验证|加载研究简报|
|idea-creator|有|是|启用|节选|尚未验证|多路构思约定|
|novelty-check|有|是|启用|节选|尚未验证|提取关键主张|
|research-refine|有|是|启用|节选|尚未验证|固定原始问题|
|experiment-plan|有|是|启用|全文|成功|建立主张与证据映射|
|experiment-bridge|有|是|启用|节选|尚未验证|优先接收实验计划|
|run-experiment|有|是|启用|节选|尚未验证|探测运行环境|
|monitor-experiment|有|是|启用|节选|尚未验证|检查在跑任务|
|analyze-results|有|是|启用|节选|尚未验证|定位结果|
|experiment-audit|有|是|启用|节选|尚未验证|排查虚假真值|
|research-review|有|是|启用|节选|尚未验证|收集研究上下文|
|auto-review-loop|有|是|启用|节选|尚未验证|人工审稿关口|
|result-to-claim|有|是|启用|节选|尚未验证|汇集结果|
|paper-writing|有|是|启用|节选|尚未验证|优先读取叙事报告|
|paper-claim-audit|有|是|启用|节选|尚未验证|收集稿件与证据|
|research-pipeline|有|是|启用|节选|尚未验证|从方向发现开始|

### 其余 71 个技能

|技能|文件|会话|刷新|指令读取|执行|核对内容|
|---|---|---|---|---|---|---|
|ablation-planner|有|是|启用|仅头部|尚未验证|—|
|alphaxiv|有|是|启用|仅头部|尚未验证|—|
|arxiv|有|是|启用|仅头部|尚未验证|—|
|auto-paper-improvement-loop|有|是|启用|仅头部|尚未验证|—|
|auto-review-loop-llm|有|是|启用|仅头部|尚未验证|—|
|auto-review-loop-minimax|有|是|启用|仅头部|尚未验证|—|
|citation-audit|有|是|启用|仅头部|尚未验证|—|
|citation-crosscheck|有|是|启用|仅头部|尚未验证|—|
|claims-drafting|有|是|启用|仅头部|尚未验证|—|
|comm-lit-review|有|是|启用|仅头部|尚未验证|—|
|deepxiv|有|是|启用|仅头部|尚未验证|—|
|dse-loop|有|是|启用|仅头部|尚未验证|—|
|embodiment-description|有|是|启用|仅头部|尚未验证|—|
|exa-search|有|是|启用|仅头部|尚未验证|—|
|experiment-queue|有|是|启用|仅头部|尚未验证|—|
|feishu-notify|有|是|启用|仅头部|尚未验证|—|
|figure-description|有|是|启用|仅头部|尚未验证|—|
|figure-spec|有|是|启用|仅头部|尚未验证|—|
|firecrawl-search|有|是|启用|仅头部|尚未验证|—|
|formula-derivation|有|是|启用|全文|成功|恒等变形与核验|
|gemini-search|有|是|启用|仅头部|尚未验证|—|
|grant-proposal|有|是|启用|仅头部|尚未验证|—|
|idea-discovery-robot|有|是|启用|仅头部|尚未验证|—|
|integrity-forensics|有|是|启用|仅头部|尚未验证|—|
|interview-cheatsheet|有|是|启用|仅头部|尚未验证|—|
|invention-structuring|有|是|启用|仅头部|尚未验证|—|
|jurisdiction-format|有|是|启用|仅头部|尚未验证|—|
|keenable-search|有|是|启用|仅头部|尚未验证|—|
|kill-argument|有|是|启用|仅头部|尚未验证|—|
|lean-formalize|有|是|启用|仅头部|尚未验证|—|
|mermaid-diagram|有|是|启用|仅头部|尚未验证|—|
|meta-apply|有|是|启用|仅头部|尚未验证|—|
|meta-optimize|有|是|启用|仅头部|尚未验证|—|
|openalex|有|是|启用|仅头部|尚未验证|—|
|overleaf-sync|有|是|启用|仅头部|尚未验证|—|
|paper-compile|有|是|启用|仅头部|尚未验证|—|
|paper-figure|有|是|启用|仅头部|尚未验证|—|
|paper-illustration|有|是|启用|仅头部|尚未验证|—|
|paper-illustration-image2|有|是|启用|仅头部|尚未验证|—|
|paper-plan|有|是|启用|仅头部|尚未验证|—|
|paper-poster|有|是|启用|仅头部|尚未验证|—|
|paper-poster-html|有|是|启用|仅头部|尚未验证|—|
|paper-slides|有|是|启用|仅头部|尚未验证|—|
|paper-talk|有|是|启用|仅头部|尚未验证|—|
|paper-write|有|是|启用|仅头部|尚未验证|—|
|patent-novelty-check|有|是|启用|仅头部|尚未验证|—|
|patent-pipeline|有|是|启用|仅头部|尚未验证|—|
|patent-review|有|是|启用|仅头部|尚未验证|—|
|pixel-art|有|是|启用|仅头部|尚未验证|—|
|prior-art-search|有|是|启用|仅头部|尚未验证|—|
|proof-checker|有|是|启用|仅头部|尚未验证|—|
|proof-orchestrator|有|是|启用|仅头部|尚未验证|—|
|proof-writer|有|是|启用|仅头部|尚未验证|—|
|qzcli|有|是|启用|仅头部|尚未验证|—|
|rebuttal|有|是|启用|仅头部|尚未验证|—|
|render-html|有|是|启用|仅头部|尚未验证|—|
|research-implement-feature|有|是|启用|仅头部|尚未验证|—|
|research-refine-pipeline|有|是|启用|仅头部|尚未验证|—|
|research-wiki|有|是|启用|仅头部|尚未验证|—|
|resubmit-pipeline|有|是|启用|仅头部|尚未验证|—|
|semantic-scholar|有|是|启用|仅头部|尚未验证|—|
|serverless-modal|有|是|启用|仅头部|尚未验证|—|
|slides-polish|有|是|启用|仅头部|尚未验证|—|
|specification-writing|有|是|启用|仅头部|尚未验证|—|
|system-profile|有|是|启用|仅头部|尚未验证|—|
|training-check|有|是|启用|仅头部|尚未验证|—|
|vast-gpu|有|是|启用|仅头部|尚未验证|—|
|web-debug-search|有|是|启用|仅头部|尚未验证|—|
|webrouter-search|有|否|启用|仅头部|尚未验证|会话缺项|
|wiki-enrich|有|是|启用|仅头部|尚未验证|—|
|writing-systems-papers|有|是|启用|仅头部|尚未验证|—|
