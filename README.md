# Etsy Listing Skills

三个独立入口支持商品定位、图片与上架文案。公共版在本仓维护；店铺运营集成见 [etsy-skills](https://github.com/easyaitech/etsy-skills)。

## 安装

克隆完整仓库，保留目录结构。在支持本地技能的宿主中分别注册三个 SKILL.md 的真实路径。Codex 可在仓库根目录执行以下命令（已有同名技能时先检查现有安装，避免覆盖）。

    mkdir -p ~/.codex/skills
    for name in etsy-product-definition etsy-listing-images etsy-listing-builder; do ln -s "$PWD/$name" ~/.codex/skills/; done

通过真实文件路径解析共享资料。给出一款商品链接或素材，指定需要定位、图片还是文案。未提供品牌档案也能开始。可选店铺示例位于 profiles/fublessings。

## 关键词服务

维护方在核实查询结果分发和缓存许可后，部署符合 [查询契约](shared/keywords.md) 的服务并设置 ETSY_KEYWORD_SERVICE_URL，eRank 凭据只放服务端。公共客户端仅查询该服务。此版本尚无预配置的生产端点；无服务时可先交付待验证候选。未获得复用许可的示例图片不得作为卖家素材分发或用于上架。

维护方可将获准分发的结果导出为查询契约中的 results JSON，在服务主机运行 `python3 tools/keyword_service.py approved.json`。它在本机 8765 端口提供 POST /keywords，通过自己的 HTTPS 反向代理对外提供服务并公布完整端点。更新快照后重启载入。由维护方在分发配置中指定地址；使用者无需自行托管、申请 eRank 凭据或提交店铺资料。尚未核实分发范围时仅加载模拟数据测试。
