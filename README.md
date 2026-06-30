# 朋友圈心理观察 · Moments Psych Observer

一个基于心理学方法的 Claude Skill，根据一个人**主动发出来给人看**的朋友圈/社交动态，谨慎地观察其心理模式。这个人可以是别人，也可以是你自己。

> 不是读心术，不是算命，不下诊断，不预测命运。
> 分析别人时，落点是"怎么相处"；分析自己时，落点是"怎么更理解和善待自己"。

## 它做什么

- **开场分流**：先问"想分析谁"，走 A 线（分析自己）或 B 线（分析别人）。
- **客观清点**：先把零散素材变成"数据"（条数、时间跨度、原创/转发、配图、代词与情绪词频率……），再逐维度推断，每条都带「线索 → 推断 → 置信度」。
- **温柔托底**：分析自己时，负面观察必配另一面，校正过度自我批判；分析别人时，措辞留余地，校正对别人的误判，最后给可落地的相处建议。

## 四条底线

1. **不诊断** —— 不用临床标签，只谈倾向。
2. **不算命** —— 描述当下，不预测命运。
3. **不下定论** —— 多用"看起来""可能"，话留余地。
4. **每个判断都有依据** —— 看不准就大方说"素材不够"。

## 目录结构

```
moments-psych-observer/
├── SKILL.md                      # 主线：约束、流程、口吻
└── references/
    ├── theory.md                 # 理论依据（大五人格 / LIWC / 依恋理论，内部参考）
    ├── self-analysis.md          # A 线：分析自己（护栏 + 报告结构）
    └── other-analysis.md         # B 线：分析别人（护栏 + 报告结构）
```

## 安装与使用

### 方式一：Claude Code（本地）

把 `moments-psych-observer/` 文件夹放进你的 skills 目录：

- 全局：`~/.claude/skills/`
- 项目级：`<项目>/.claude/skills/`

之后在对话里说"帮我分析一下这段朋友圈"即可触发。

### 方式二：上传 `.skill` 包

`dist/moments-psych-observer.skill` 是打包好的分发文件，可直接上传到支持 skill 的平台（如小红书）或导入 Claude。

## 重新打包

修改 `moments-psych-observer/` 后，用 Anthropic 官方 `skill-creator` 重新打包：

```bash
python skill-creator/scripts/package_skill.py moments-psych-observer ./dist
```

## 免责声明

本工具仅用于自我觉察与人际理解的辅助，**不构成任何心理诊断、医疗建议或对他人的定论**。真正了解一个人靠真实交往，朋友圈只是起点。

## License

[MIT](LICENSE)
