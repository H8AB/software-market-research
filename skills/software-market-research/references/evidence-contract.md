# Evidence contract v1

`assets/research-template.json` 是结构模板。字符串用用户语言；键名和枚举固定。日期为 `YYYY-MM-DD`，每份任务单独保存；`as_of` 使用用户所在时区的日期。所有 ID 在自己的集合中唯一。

## 顶层对象

- `schema_version`: `"1.0"`。
- `meta`: `topic`、`stage`（idea/existing）、`markets` 字符串列表、`as_of`、`language`（zh/en）、`status`（draft/complete）、`coverage`（live/limited/offline）、`demo` 布尔值。
- `brief`: `buyer`、`job`、`decision_question`、`constraints` 字符串列表、`assumptions` 列表、`product_url`（公开 http(s) URL 或 null）。
- `sources`: `id`、`title`、`url`、`publisher`、`source_type`（official/customer/industry/secondary）、`accessed_at`、`published_at`（日期或 null）、`note`。
- `evidence`: `id`、`source_id`、`observation`、`kind`（fact/estimate/opinion）、`dimension`（demand/competition/potential/distribution/risks）、`period`（适用期间描述）、`limitations`。
- `claims`: `id`、`text`、`status`（supported/hypothesis/unknown）、`evidence_ids`、`confidence`（low/medium/high）、`confidence_reason`、`implication`。支持性结论至少引用一个证据；高置信结论只允许 supported 且跨两个不同 publisher，仍由人判断独立性与语义。未知项不能写成高置信。
- `sections`: demand/competition/potential/distribution/risks，各为 claim ID 列表。一个 claim 可归入多个维度，但文字需明确实际支持范围。
- `competitors`: `name`、`relationship`（direct/adjacent/substitute）、`positioning`、`pricing`（注明观察日、币种、计费口径或未知）、`evidence_ids`、`unknowns` 列表。
- `market_model`: null 或下述市场模型。
- `build_plan`: null 或对象，包含 `customer`（首个客群）、`wedge`（差异切入点）、`mvp_features`（最小功能字符串列表）、`pricing_hypothesis`、`first_channel`（首批客户的具体触达路线）、`claim_ids`、`milestones`。每个里程碑包含 `name`、`deliverable`、`gate`（继续/停止门槛）、`effort_days`（非负人天估计）。proceed 必须有此对象；validate 可提供实验通过后才成立的条件路线。
- `decision`: `recommendation`（proceed/validate/pivot/stop/inconclusive）、`rationale`、`claim_ids`、`counterarguments` 列表、`revisit_triggers` 列表。
- `experiments`: `hypothesis`、`method`、`metric`、`pass_threshold`、`fail_action`、`cost_days`（非负数）、`claim_ids`。
- `gaps`: 字符串列表，显式记录缺失数据、渠道或反证。
- `search_log`: `query`、`channel`、`outcome`（read/blocked/no_results/not_run）、`note`。
- `visuals`：可选对象或 null；用于图文报告的精炼表达，结构如下。旧任务可不包含此字段，仍会使用随包插画和语义图标。

## 视觉内容

`visuals` 对象包含以下全部键，列表无资料时可为空，禁止以虚构数字或界面填充：

- `headline`：报告短标题（不超过 60 字符）；`summary`：结论短注（不超过 180 字符，中文建议 60–90 字）。
- `hero_image`：图片对象或 null；null 使用随包 AI 概念插画。
- `journey`：步骤列表，每步含 `title`、`caption`、`icon`、`claim_ids`。用于展示客群任务与痛点，不暗示测量过转化或因果。
- `highlights`：五维短判断列表，每项含 `dimension`、`title`、`caption`、`claim_ids`。title 不超过 60 字符、caption 不超过 120 字符；中文建议分别 8–16 字、15–30 字。意义应与被引用结论一致。
- `competitor_cards`：列表，每项含 `name`（匹配 competitors）、`image`（对象或 null）、`badge`、`price_label`、`features`（短语列表）、`evidence_ids`。
- `pricing_points`：有已核实价格时填写，每项含 `name`、`amount`（非负）、`currency`、`unit`、`billing_note`、`evidence_ids`。只有相同币种和单位才绘制同图；即使单位相同，配额与功能差异仍必须说明，不能自动称为等价比价。年付折算在 billing_note 给出公式和原价。

图片对象包含 `path`、`alt`、`kind`（screenshot/illustration）、`caption`、`source_url`（公开 URL 或 null）、`captured_at`（日期或 null）。截图必须有来源和日期。使用相对于 research.json 的路径，不允许越出任务目录、绝对路径或网络自动下载。导出内嵌 PNG/JPEG/WebP，不接受可执行 SVG。单图不超过 8 MiB、自定义图片合计不超过 20 MiB。

图标可选 search/team/monitor/bell/lock/layers/target/chart/route/shield/code/check/stop/arrow/question/coin；未知名称使用 search。这些图标是流程和概念符号，不是竞品官方标志。截图内容的商标及原始页面权利归原权利人；概念插画不构成事实证据。

## 市场模型

`currency`（三位大写币种代码）、`horizon_months`（1–120）、`scenarios`（恰好 low/base/high，顺序不限）。每个情景包含：

- `name`、`accounts`（潜在付费账户，非负整数）、`annual_price`（每账户年费，非负数）；
- `serviceable_share`（0–1）、`reachable_accounts`（指定期间内可有效触达且可服务的去重账户，非负整数）；
- `conversion`（0–1）、`capacity_accounts`（期间内最大能交付的付费账户，非负整数）；
- `gross_margin`（0–1，不含获客和固定研发成本）；
- `evidence_ids`（可以为空，此时必须明确所有输入均是假设）、`assumptions`（非空字符串列表，说明每个输入如何获得或为何假设）。

每个输入在 assumptions 中逐项写清来源证据 ID 或假设；不能只给一组 ID 让读者猜对应关系。观测数据、厂商估计、团队假设分开。使用 `market-sizing.md` 的公式。

## 检查的边界

校验器检查字段、类型、枚举、ID 引用、日期、数值范围、价格模型子集关系和部分覆盖缺口。
`--strict` 将警告转为非零退出码，适合发布前检查；它不能验证网页真实性、引用是否真正支持结论、转载来源是否独立、访谈是否具有代表性。
draft 可以缺数据但会提示；complete 应包含来源、证据、结论、竞品、检索记录和各维度内容。experiments 可以为空：直接基于公开信息完成分析和结论，不要求先访谈或做实验。研究受限时允许 complete + inconclusive + gaps，警告要公开保留。
不得通过重复来源或虚构信息消除缺口。示例或模拟任务始终 `demo: true`，不得冒充实盘调研。
