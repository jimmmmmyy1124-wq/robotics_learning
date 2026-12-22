<!-- ARIS-CODEX:BEGIN -->
## ARIS Codex Skill Scope
ARIS skills installed in this project: 89 entries.
Manifest: `.aris/installed-skills-codex.txt`
ARIS repo root: `C:\Users\Jimmy Yuan\AppData\Local\ARIS\Auto-claude-code-research-in-sleep`
Project skill path: `.agents/skills/<skill-name>`
For ARIS workflows, prefer the project-local skills under `.agents/skills/`.
Do not edit or delete junctioned skills in place; update upstream or rerun:
`powershell -NoProfile -ExecutionPolicy Bypass -File "C:\Users\Jimmy Yuan\AppData\Local\ARIS\Auto-claude-code-research-in-sleep\tools\install_aris.ps1" "D:\robotics_learning\ARIS_Research" -Platform codex -Reconcile`
<!-- ARIS-CODEX:END -->

## 本项目科研工作原则（用户维护）

默认用中文交流，可保留英文术语。仅在 D:\robotics_learning\ARIS_Research 下开展科研工作，按用途归档，不改动上级目录资料。VAM、OASIS 各放对应的原论文复现，experiments 放探测、创新、对照和消融实验，papers 放文献、报告和论文。不要通过联接改写官方工具或技能。

聚焦长时程具身任务的视觉记忆构建、远中近三层记忆压缩、历史检索与问答。先复现原论文，再用探测实验识别真实缺陷，然后提出有针对性的算法创新。说明实际问题、研究动机、价值与新颖性。借鉴其他论文的底层原理，避免盲目堆叠模块。用户后续提供的科研创新指导思想文件作为研究原则，保留技术实现的选择空间。

所有实验保留原始数据、日志、参数、配置、代码版本和随机种子。严禁伪造结果或参考文献，完整披露负面结果。明确区分实测结果、理论推断和待验证假设。按高水平论文标准批判性审查，以证据说明赞成或反对的理由，避免迎合或无依据否定。

研究方向选择、重大方向变更必须先获用户确认。未经确认不得调用付费 API、开展大规模 GPU 实验、启动长时间自动任务或投稿。

### 纯 Codex 工作流

主执行者使用当前账号可用的高能力 GPT。审稿时每轮新建独立 Codex 子智能体，尽可能隔离上下文，只提供必要材料与评审标准。使用同系列模型时，报告和结论必须标明 same-family、provisional，不能作为跨模型独立验证。没有可用子智能体时暂停并说明。禁用外部审稿服务和自动回退。

调用前阅读具体 SKILL.md，对支持的参数显式传入以下值。未支持的参数由主执行者按以下规则手动把关，必要时拆成单步执行。

- AUTO_PROCEED = false。关键决策等待用户确认。
- HUMAN_CHECKPOINT = true。每轮审稿后先汇报问题并等待用户确认，再修改或进入下一轮。
- AUTO_WRITE = false。前期不自动进入完整论文写作。


参数示例（以当前技能正文为准）：
- research-pipeline 传入 AUTO_PROCEED: false, human checkpoint: true, auto_write: false。
- idea-discovery 传入 AUTO_PROCEED: false。auto-review-loop 传入 HUMAN_CHECKPOINT: true。
- 审稿记录写明实际模型、review_independence: same-family 和 acceptance_status: provisional。审稿不可用时不放行。
- 本项目不启动 Goal Pulse、后台定时器或其他长时自动化，除非用户明确确认。维护时沿用现有执行策略，参照项目中文说明。
