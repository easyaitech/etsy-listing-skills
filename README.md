# Etsy Listing Skills

三个独立入口支持商品定位、图片与上架文案。公共版在本仓维护；店铺运营集成见 [etsy-skills](https://github.com/easyaitech/etsy-skills)。

## 安装

克隆完整仓库，保留目录结构。在支持本地技能的宿主中分别注册三个 SKILL.md 的真实路径。Codex 可在仓库根目录执行以下命令（已有同名技能时先检查现有安装，避免覆盖）。

    mkdir -p ~/.codex/skills
    for name in etsy-product-definition etsy-listing-images etsy-listing-builder; do ln -s "$PWD/$name" ~/.codex/skills/; done

通过真实文件路径解析共享资料。给出一款商品链接或素材，指定需要定位、图片还是文案。未提供品牌档案也能开始。可选店铺示例位于 profiles/fublessings。

## 关键词服务

默认查询 https://yanggedianzhang.com/trend-radar/keywords ，契约见 [查询说明](shared/keywords.md)。已有搜索量会直接返回；没有的会去补查，命令会多等一会儿。改地址时设置 ETSY_KEYWORD_SERVICE_URL。无服务时可先交付待验证候选。未获得复用许可的示例图片不得作为卖家素材分发或用于上架。
