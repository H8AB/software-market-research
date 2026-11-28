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
