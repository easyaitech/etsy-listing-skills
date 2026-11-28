# 维护方关键词服务

调研范围不明先问。已选关键词调研或要求核验门槛时，确认目标国家，按商品与意图列完整词组。卖家明确跳过新查询时仅复用有效、同市场同口径数据。查询先用已经保存的搜索量；没有的会去补查，这条命令会多等一会儿。按本文真实路径定位 ../tools/keywords.py（下例 ROOT 为本文所在目录的父目录），从任意工作目录运行：

    python3 "$ROOT"/tools/keywords.py US "wood ring" "opal band"

单次最多 100 个词，超量分批调用。仅发送市场和候选词。输入契约为 POST JSON，字段 market、keywords。返回 JSON 对象含 results 数组，每个词一行，含 keyword、market、status。ok 行还需 source、metric、window、observed_at、value（数值或含 min/max 的区间）；暂无数据用 missing，查询失败用 error。零为有效值。核对原词、时效、目标国家与指标，只有可比的 eRank Average Searches 月均搜索估算进入对应门槛判断。区间用整个区间判定。缓存有效期由服务维护方声明；未知时先核实。

服务未配置、超额、无数据或失败时说明缺口，让卖家选择等待或先看标为待验证的候选稿；可采用卖家已有的数据。保持硬门槛未满足的稿件为候选。小众词按意图评估，gift、anniversary、handmade 与文化相关词仅按已确认事实扩展。
