# exp

- `current/`：现在用的实验。所有实验共用的（规格清单、guideline、训练数据、prompt 文字、脚本）在顶层，
  每次实验自己的（配置、测试文档、运行输出、结果）在 `current/experiments/<名字>/`。见 `current/README.md`。
- `archive/`：之前各轮实验的原样归档（第一轮试跑、第二轮 GPT 运行和 gold 审阅、Sonnet 的第三轮）。见 `archive/README.md`。
