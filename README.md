# 三省六部 · 史料库

> 一部可检索、可双链的「三省六部制」史料与词条库：从秦汉三公九卿的草创，到隋唐定制的成熟，再到宋元明清的更迭与清末的转型，附东亚传播与现代研究的启发。
>
> A linked, searchable corpus of China's Three Departments and Six Ministries (三省六部) — from Qin-Han origins to Tang codification, Song-Yuan-Ming-Qing transformation, and its afterlife in East Asia and modern organization theory.

## 这是什么

- **51 篇词条**：四段式结构（定义 / 关键事实 / 双链关系 / 来源），每条都带原文摘录，不写无出处的话。
- **205 篇语料、约 237 万字**：维基百科条目 121 篇 + 维基文库原典 84 卷。
- **14 组资料卡**：按板块编目，保留篇名、字数与原始链接。
- **Obsidian 就绪**：全库为 Markdown + `[[双链]]`，克隆后用 Obsidian 直接打开即可漫游。

原典覆盖面：

| 典籍 | 卷次 |
|---|---|
| 唐六典 | 卷一至卷三十（全） |
| 通典·职官典 | 卷十九至卷二十六 |
| 唐会要 | 卷五十七至卷六十 |
| 旧唐书·职官志 | 卷四十二至卷四十四 |
| 新唐书·百官志 | 卷四十六至卷四十八 |
| 宋史·职官志 | 卷一百六十一至卷一百七十二 |
| 元史·百官志 | 卷八十五至卷九十二 |
| 明史·职官志 | 卷七十二至卷七十六 |
| 清史稿·职官志 | 卷一百一十四至卷一百一十九 |

## 目录

```
wiki/
├── 00-索引/     总索引、时间线、术语对照
├── 10-词条/     51 篇，按「演进 / 定制 / 更迭 / 启发」四板块
├── 20-资料卡/   14 组编目
└── 30-语料/     205 篇全文（含出处与字数）
crawl/           抓取脚本与种子清单
manifest.json    抓取清单
```

## 怎么用

**Obsidian**：克隆仓库 → Obsidian「打开文件夹作为仓库」→ 选本目录 → 从 `wiki/00-索引/总索引.md` 或 `时间线.md` 进入。双链、关系图谱、Tag 面板都可用。

**纯阅读**：从 `wiki/00-索引/时间线.md` 顺着朝代读，每条末尾都有对应的词条链接。

**重新抓取**：

```bash
python3 -m venv .venv && .venv/bin/pip install scrapling markdownify beautifulsoup4
.venv/bin/python crawl/spider.py            # 全量
.venv/bin/python crawl/spider.py tang       # 单组
```

## 四板块

| 板块 | 内容 |
|---|---|
| 演进·草创 | 三公九卿、丞相、尚书台、中书监、侍中、北周六官、隋文帝开皇定制 |
| 定制·唐代 | 三省六部本体、政事堂、六部二十四司、九寺五监、御史台、官品、科举、府兵、均田、租庸调、节度使、鸿胪寺、将作监 |
| 更迭·宋元明清 | 二府三司、行中书省、胡惟庸案废相、内阁、军机处、君主专制、清末新政 |
| 启发·东亚与研究 | 律令制、日本二官八省、钱穆、陈寅恪、分权制衡、官僚制、事业部制 |

## 与 edict 的关系

本项目是**史料层**，不是框架代码。[cft0808/edict](https://github.com/cft0808/edict) 把三省六部制搬进了多智能体编排：太子分拣、中书拟旨、门下封驳、尚书派发、六部执行。若要给那套架构找制度依据——封驳权从何而来、六部为何是这六个、废相之后权力去了哪里——本库可直接引用原文。

## 数据来源与许可

- 维基百科条目：CC BY-SA 4.0，逐篇保留原文链接与署名要求，衍生内容同协议发布。
- 维基文库古籍：原文属公有领域，整理版权归维基文库贡献者。
- 词条文本、索引、脚本：MIT。

详见 [DATA-LICENSE.md](DATA-LICENSE.md) 与 [NOTICE.md](NOTICE.md)。

## 贡献

v1.1 起缺页概念已清零（补入均田制、租庸调制、节度使、鸿胪寺、将作监、君主专制、事业部制），孤兒页 0。

可续：扩抓《通典》职官典卷二十七至卷四十、《文献通考》职官考；补御史台以下台馆（如秘书省、殿中省已收未立条）。补词条请遵守「事实必标出处、不编造、每篇至少两条双链」。

## 改進建議 / Feedback

此倉長期開放改進窗口，舉凡錯漏、功能、用法與文件之議，皆樂於收受。填表時於「這是哪一個專案」選本倉即可；選單最末有「其他」，可自由填寫。

- **[填寫改進意見表單](https://ecny0csqbqji.feishu.cn/share/base/shrcnwH7uzeamx0a1tLhLMfnfuc)**
- **[全部專案總覽](https://tmnfjk6m-max.github.io/project-feedback/)**

Suggestions are welcome through the Feishu feedback form: https://ecny0csqbqji.feishu.cn/share/base/shrcnwH7uzeamx0a1tLhLMfnfuc
