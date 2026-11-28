# 市场潜力：把数量、价格和触达分开

## 单位与基数

定义付费单位（组织/团队/席位/个人），不混用。一个企业内多个席位不能同时当成多个企业加总。
优先来源可审查的组织数量、合资格用户规模或可服务客户名录；数据年份、地区和统计口径必须贴近任务。
若只有宽泛行业报告，不能把整个大行业收入作为软件 TAM。说明无法可靠估计的原因，并设计获取基数的动作。

## 本版本模型

适用于按付费账户年费计价的订阅软件。用量计费、交易抽佣、一次性授权与广告变现需另建公式，不能硬塞模板。

```text
TAM_ARR = potential_accounts × annual_price
SAM_accounts = potential_accounts × serviceable_share
SAM_ARR = SAM_accounts × annual_price
SOM_accounts_at_horizon = min(reachable_accounts × conversion,
                              capacity_accounts,
                              SAM_accounts)
SOM_ARR_at_horizon = SOM_accounts_at_horizon × annual_price
gross_profit_run_rate = SOM_ARR_at_horizon × gross_margin
```

reachable_accounts 不得超过 SAM_accounts。SOM 是 horizon_months 末的付费账户与年化收入运行率，**不是**期间累计收入、净利润或已签订单。不在这里扣获客费与固定成本；不要把毛利称为盈利。
默认模型忽略期内流失与扩张，必须在假设中说明。如果这些因素影响判断，另行建 cohort 模型或降低置信度。

## 情景与敏感性

low/base/high 为三个自洽情景，不是置信区间。每项输入写来源或“假设”，不要把假设包装成市场数据。展示金额与期末 ARR 的区别。
对 base 情景的转换率和价格各做 ±20% 单变量敏感性（转换率最高 1）。容量成为瓶颈时，提高转换率也可能没有收入增量；应向用户解释瓶颈。
若三个情景的最终 SOM ARR 并非低到高，检查是否命名不当或假设相互抵消，保留解释而非自动改数。

与 top-down 报告交叉检查只用于发现数量级冲突。不要平均不兼容的市场定义，也不要假定获得 1% 市占率。

## 下一步商业验证

优先估计当前团队可以接触并服务的首批客户。例如以合资格外联账户 × 回复 × 试用 × 付费估算，并逐项验证。
CAC、回本期和 LTV 仅在拥有与业务相符的数据时计算。没有真实留存曲线，不使用无限期 ARPU/流失率公式制造确定性。
