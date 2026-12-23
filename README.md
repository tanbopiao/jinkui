# 金匮 · 档案快照冷备（jinkui）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
道统算子谱单算子仓：`jinkui` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。

## 定名语义与工程映射

| 道统语义 | 工程语义 |
| --- | --- |
| 金匮藏书，石渠兰台 | 关键状态快照归档，只增不覆盖 |
| 一卷一名，再藏别卷 | 同名再存生成 v2/v3… 新卷，旧卷永不被改写 |
| 卷目在册 | jsonl 索引逐卷追加，入藏记录可回溯 |
| 开卷对验 | verify 重算哈希核对，篡改现形 |
| 无卷可查 | 未知名或缺卷如实报 False，不误判 |

- 道统出处：金匮藏书，石渠兰台
- 工程映射：关键状态快照归档，只增不覆盖

## 快速开始

```bash
# 全量测试（5 测）
python3 -m unittest discover -s . -p "test_*.py"

# CLI 自检（六断言）
python3 jinkui_cli.py self

# 流程演示
python3 jinkui_cli.py demo
python3 examples/demo.py
```

## 六件套

| 件 | 文件 | 说明 |
| --- | --- | --- |
| 核心 | `jinkui.py` | Archive：snapshot 版本化入藏、jsonl 索引只增、verify 哈希核验 |
| 测试 | `test_jinkui.py` | 5 测：首卷哈希、同名不覆盖、索引追加、篡改现形、核验通过 |
| CLI | `jinkui_cli.py` | self 六断言自检 + demo 流程演示 |
| 示例 | `examples/demo.py` | snapshot → 同名再存 → verify → 篡改现形 路径自举演示 |
| 回归锚 | `tests/regression.md` | R1 只增不覆盖 / R2 哈希核验 / R3 未知名与缺卷不误判 |
| 文档 | `README.md` | 定名语义、工程映射、快速开始 |

## 保存价值与利用方案

关键状态快照与体系班次调度同谱：每小时进化班次、元神自治进化、台账同步，都产生「值得永久留存的历史状态」。利用方案：体系内关键状态（班次终态、台账版本、治理决议原文）统一走金匮式入藏——同名再存只加新卷不改旧卷，事后可回放任一历史时刻；索引在册、哈希对验，任何一卷被调包都当场现形。

生长纪律：本地生长自由，推送远端需治理决议发令。

MIT Licensed

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is jinkui?**
金匮 · 档案快照冷备（jinkui） (jinkui) — bash. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 -m unittest discover -s . -p "test_*.py"
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
