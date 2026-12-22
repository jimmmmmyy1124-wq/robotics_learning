# ARIS 安装与使用说明

**从 Codex 打开 D:\robotics_learning\ARIS_Research，开始新对话。** ARIS 是一组按任务组织的科研操作说明和辅助脚本。选中技能后，Codex 按其步骤工作。安装本身不会启动研究任务。

## 安装记录

2026-12-18（本机 UTC+8），Windows 原生 PowerShell 7.6.9，RemoteSigned。Git 2.55.0.windows.3，Codex CLI 0.150.1，Git Bash 5.3.15 可用，未使用 WSL。PATH 中 python 是 WindowsApps 别名，验收采用 Codex 自带 Python 3.12.14，未改 PATH 或 Python 环境。

[官方仓库](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) 的 main 浅克隆，按提交 cc50a8d9471dc39dbda1c6487ffcb65deeda3e96 标识版本。参见 [Codex 说明](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/cc50a8d9471dc39dbda1c6487ffcb65deeda3e96/skills/skills-codex/README.md)。

项目外本次新增的 ARIS 持久文件仅有以下两处。

- C:\Users\Jimmy Yuan\AppData\Local\ARIS\Auto-claude-code-research-in-sleep （完整工作树和 .git，保留此路径）
- C:\Users\Jimmy Yuan\.aris\repo （官方脚本创建的仓库路径指针）

Codex 自身启动时还会维护其运行状态及日志。未改全局技能、项目外配置或执行策略。仓库中含其他平台的源文件，项目只链接 skills/skills-codex。未安装外部审稿扩展或客户端。

## 项目布局

~~~text
ARIS_Research/
  .agents/skills/    88 个技能联接及 shared-references 共享参考
  .aris/             清单、审稿配置、安装日志、检查脚本及结果
    tools/           指向官方辅助工具的联接
  VAM/               VAM 原论文复现
  OASIS/             OASIS 原论文复现
  experiments/       探测、创新、对照和消融实验
  papers/            文献、报告与论文
  AGENTS.md          官方维护区及项目科研原则
  ARIS_安装与使用说明.md
~~~

四个科研目录当前为空。联接直接指向仓库，切勿在联接内改写或递归删除文件。完整清单见 [.aris/installed-skills-codex.txt](.aris/installed-skills-codex.txt)。

## 工作方式

主执行者沿用账号可用的高能力 GPT（检查时配置为 gpt-6.3-astra）。[审稿配置](.aris/reviewer.json) 选择 codex。官方 reviewer_route.py 的普通档实测返回 native、spawn_agent、gpt-6-astra、xhigh。模型可用性须在实际审稿时确认。每轮使用新的独立上下文，记录实际身份。同系列评审标记 same-family 和 provisional，不能充当跨模型验证。

[AGENTS.md](AGENTS.md) 在官方区块外设置人工确认规则。三个偏好是调用参数和行为要求，不是全局开关。方向选择等待确认，每轮评审后先汇报再等批准，前期不自动写全文。涉及付费、长任务、重大方向调整、大规模 GPU 或投稿均须另行确认。

## 如何调用

输入美元符号，在技能选择器中搜索短名，选择带 aris: 前缀的项目项。下列示例供以后使用。首次先做文末的离线测试。

|任务|建议顺序或输入|
|---|---|
|复现|先提供原文和仓库版本。research-lit 梳理证据 → experiment-plan 定义复现指标 → experiment-bridge 核对实现交接 → 经确认后 run-experiment → monitor-experiment → analyze-results → experiment-audit → result-to-claim 判断证据支持哪些结论。|
|制定计划|$aris:experiment-plan 仅根据我提供的 VAM 材料列复现条件、对照组和验收指标，缺失信息标待确认，不运行。|
|调研|$aris:research-lit 梳理历史问答中的视觉记忆方法，逐项给出处，区分论文报告与实测。|
|创新|先用探测实验定位失败模式，再用 idea-creator 提方案、novelty-check 查重、research-refine 收敛。综合入口为 $aris:idea-discovery 围绕已证实的失败模式提出方向 — AUTO_PROCEED: false。|
|审稿|research-review 适合单次评审。多轮入口为 $aris:auto-review-loop 审查指定报告 — HUMAN_CHECKPOINT: true。每轮只报告证据与问题，等待确认后再改。|
|写作|经确认后用 paper-writing 组织论文，再用 paper-claim-audit 对照原始证据。|
|完整流程|仅在明确批准后使用 $aris:research-pipeline 研究主题 — AUTO_PROCEED: false, human checkpoint: true, auto_write: false。仍需逐阶段遵守项目审批规则。|

其余技能涵盖检索、绘图、证明、专利、报告与工具集成。没有配置额外服务。检索可能需要网络和相应 API 密钥，训练及监控需代码、数据、环境、算力和日志权限，远程运行需服务器凭据，论文编译需 TeX 工具链，Overleaf、飞书等需单独授权。主线自带的 gemini-search 等条目只安装说明，未开通服务。未验证这些外部功能。

## 验收与重新加载

- **A 文件安装通过**。原项目为空。官方 install_aris.ps1 显式指定 -ProjectPath 和 -Platform codex -All，先加 -DryRun 再正式执行。88/88 个 SKILL.md 可读，与上游路径一致。上表 17 个核心技能全部通过。89 个技能及参考联接和 1 个工具联接有效。复查复用 89 项，冲突、删除、新增均为零。详见 .aris 下 dry.log、install.log、recheck.log、verified.json。
- **B 本机 Codex 发现通过**。新启的 app-server 对本项目执行 skills/list，返回 88 个 repo 级 ARIS 项且全部启用，技能错误列表为空。日志另有两条图标路径警告。详见 discovery.json、discover.log。此检查不代表原桌面会话已刷新或所有正文同时载入。
- **C 有限执行验证**。本次直接读取 formula-derivation 正文并按流程写出 [代数测试](.aris/smoke.md)，目标未变，COHERENT AS STATED，441 组整数校验通过。另实际执行审稿路由解析，见 route.json。未通过桌面选择器发起模型调用，未逐一运行核心流程、审稿或真实实验。
- **文件保护**。before.csv 与 after.csv 对比项目外原资料路径、大小和修改时间一致（不遍历 .git 内部）。上级目录原已有 ARIS_Research，未新增其他同级项。未提交、推送或调用付费 API。

打开本项目新对话后搜索 formula-derivation，选中后输入“只推导实数平方差公式，输出到 .aris/restart-check.md，不联网，不启动其他工作流”。检查生成的推导、假设和状态。若选择器未显示项目技能，完全退出 Codex 再打开此目录，检查项目是否受信任及联接目标。无需重启 Windows。

## 维护（PowerShell 7）

先关闭正在运行的科研任务，备份项目 AGENTS.md 和 .aris 内的配置与清单（跳过 tools 联接）。以下各项按需执行。

~~~powershell
$p = 'D:\robotics_learning\ARIS_Research'
$r = 'C:\Users\Jimmy Yuan\AppData\Local\ARIS\Auto-claude-code-research-in-sleep'
$i = Join-Path $r 'tools\install_aris.ps1'
Set-Location $p
# 复查识别与文件
$py = "$HOME\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
& $py -B .aris\discover.py
& $py -B .aris\verify.py
# 修复预演
& $i -ProjectPath $p -Platform codex -Reconcile -All -DryRun
~~~

更新前运行 git -C $r status，工作树干净时用 git -C $r fetch origin main 和 git -C $r diff --stat HEAD FETCH_HEAD 审查变更。确认后运行 git -C $r merge --ff-only FETCH_HEAD。联接内容随仓库立即变化。复核新版脚本，再执行修复预演，确认无冲突和意外删除后去掉 -DryRun 执行，最后复查。不要强制覆盖。

卸载预演用以下命令，确认只涉及受管项后再去掉 -DryRun。保留自定义原则、审稿配置、验收记录和科研资料。用户仓库及指针应先核实无其他项目依赖，再决定是否清理。

~~~powershell
& $i -ProjectPath $p -Platform codex -Uninstall -DryRun
~~~
