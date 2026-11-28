# Contributing

欢迎贡献案例、研究方法修正、报告改进和兼容性反馈。

修改通用技能请编辑 `skills/software-market-research/`；不要手工维护一份 WorkBuddy 副本。用 `python3 tools/package_skill.py` 生成安装包。

提交前执行：

```sh
python3 -m unittest discover -s tests -v
python3 skills/software-market-research/scripts/research.py validate examples/uptime-scan.json --strict
python3 tools/package_skill.py
```

改变报告结构时，另用一个新的 `--out` 目录生成 HTML，检查桌面、窄屏、附录、引用和金额口径。示例已包含的输出可在明确更新时先删除对应生成文件，再重新生成。

行为调整请给一个可复现的请求、原始来源和预期行为。结构测试通过不等于模型行为验证通过；在 PR 中写清实际运行了哪个宿主、版本和工具。

只提交你有权公开的数据。不要提交凭据、客户身份、私有经营数据或整篇受版权保护材料。公开示例应标明演示范围、访问日期和限制；模拟数据必须标记 demo。

本项目采用 MIT。第三方材料请保留链接与权利说明，不把外部内容改称本项目所有。
