# @ggerganov（Georgi Gerganov）

## 0. 元信息

| 字段 | 内容 |
|------|------|
| 平台 | X |
| 链接 | https://x.com/ggerganov |
| 采集时间 | 2026-11-28 ~09:15 Asia/Shanghai |
| 显示名 / handle | Georgi Gerganov / @ggerganov |
| 开号时间 / 账号年龄 | 2015-05-27（约 11 年 6 个月） |
| 粉丝 / 关注 / 帖量 | 75440 / 299 / 1835 |
| 蓝标 / 认证类型 | verified=true；verified_type=blue |
| 媒体数 / listed | media=319；listed=1470 |
| 备注 | 粉关比约 **252.3:1**，极健康。Bio：24th at the Electrica puzzle challenge；building [ggml-org](https://github.com/ggml-org)；engineer @huggingface。站点 [github.com/ggerganov](https://github.com/ggerganov)。用户 id：3300401027。近采 get_users_posts 2 页共 50 条（原创 6、引用 4、回复 13、转帖 27），覆盖 2026-10-05 18:23 至 2026-11-24 22:49 Asia/Shanghai。近 7 天几乎静默（仅 2 条转帖，无主帖）。主帖+引用只有 10 条，但曝光中位数约 27264，书签中位数 135——发得少，单条是资产。判定：**可学**（发布说明写成可粘贴命令和 Day-0 支持，而不是庆典转发）。 |

## 1. 一句话定性

llama.cpp 的发布账号：把版本、硬件和改进写成读者马上能跑的一行命令；里程碑很能赚赞，真正被收藏的是那行命令。

## 2. 人设与定位

- **Bio 承诺：** 在做 ggml-org，身份是 Hugging Face 工程师，外链 GitHub。没有增长话术。
- **时间线实际：** 近七周时间线以转帖和回复为主（50 条里 27 条转帖）。自己开口的时候，几乎都是版本发布、Day-0 模型支持、一行 `llama serve`、基础设施博客。置顶即 2026-11-13 的 v1.0.0。近 7 天没有新主帖，节奏跟着发布走，不跟日历走。
- **目标受众：** 在本地跑模型的工程师，以及把 llama.cpp 嵌进产品的人。
- **差异点 / 人设钩子：** 他不解释「什么是本地推理」，直接给参数。读者是来复制命令的。
- **与 Bio 的错位：** 没有。Bio 很短，时间线也把话留给仓库和命令。

## 3. 内容母题地图

| 母题 | 约占比 | 代表帖 | 互动摘要 |
|------|--------|--------|----------|
| 版本发布（高曝光） | 高 | [llama.cpp v1.0.0](https://x.com/ggerganov/status/2121246103312212124) → [HF 博文](https://huggingface.co/blog/ggml-org/llama-cpp-v1) | 398618 曝 / 4668 赞 / 235 回复 / 1148 藏，BIR≈0.288%，B/L≈0.25 |
| 可粘贴命令（高 BIR） | 中，近窗最值得学 | [Qwen3.8-27B + DFlash 的 llama serve 命令](https://x.com/ggerganov/status/2107462737211056421) | 44426 曝 / 833 赞 / 39 回复 / 738 藏，BIR≈1.661%，B/L≈0.89 |
| Day-0 模型支持 | 中 | [Day-0 support for EmbeddingGemma 2](https://x.com/ggerganov/status/2107513582925853030) | 27264 曝 / 679 赞 / 24 回复 / 174 藏，BIR≈0.638%，B/L≈0.26 |
| 舞台与奖状（虚荣赞） | 低条数 | [llama.cpp 出现在 Windows 活动台上](https://x.com/ggerganov/status/2107908265032229261) | 36350 曝 / 730 赞 / 47 回复 / 66 藏，BIR≈0.182%，B/L≈0.09 |
| 工程账本 | 低条数 | [用 HF Buckets / Jobs 撑住 CI](https://x.com/ggerganov/status/2122331536150114728) | 21708 曝 / 245 赞 / 31 回复 / 60 藏，BIR≈0.276%，B/L≈0.24 |

## 3.5 Top5 高互动帖（便于临摹）

近采窗口主帖+引用按**阅读量**取 Top5。第 3 条曝光不是最高，却是近窗最该临摹的。

| # | 帖子 | 曝光 | 赞 | 回复 | 可学钩子 / 慎学 |
|---|------|------|----|------|-----------------|
| 1 | [llama.cpp v1.0.0 is now available](https://x.com/ggerganov/status/2121246103312212124)（2026-11-13 22:17 Asia/Shanghai）→ [博文](https://huggingface.co/blog/ggml-org/llama-cpp-v1) | 398618 | 4668 | 235 | 可学：版本号当标题，正文只留「可去的地方」。1148 藏已经很多，但 BIR 只有 0.288%，B/L≈0.25，是里程碑，不是教程。 |
| 2 | [v0.6.0：Clef、Qwen3.8-Flash-Next、Metal 性能、新 API，站点也刷新了](https://x.com/ggerganov/status/2107190267887632462)（2026-10-06 03:24）→ [llama.app](https://llama.app) | 112338 | 902 | 30 | 可学：用四条具体能力代替「很大的更新」。BIR≈0.258%，和 v1.0.0 同一量级。 |
| 3 | [若在用 Qwen3.8-27B + MTP，请升级到 DFlash，并给出完整 llama serve 命令](https://x.com/ggerganov/status/2107462737211056421)（2026-10-06 21:27） | 44426 | 833 | 39 | 可学：对象（谁该升级）+ 一行可复制命令 + 依赖的版本。近窗最高 BIR≈1.661%，B/L≈0.89，接近「收藏=认可」。 |
| 4 | [llama.cpp 登上当天的 Windows 活动舞台，软硬件终于走在一起](https://x.com/ggerganov/status/2107908265032229261)（2026-10-08 02:57） | 36350 | 730 | 47 | 对照：舞台和社区致谢，730 赞只有 66 藏，B/L≈0.09。这是虚荣赞，不是资产。 |
| 5 | [v0.7.0，给 128GB Mac/Spark 的一行 llama serve](https://x.com/ggerganov/status/2111146995003924576)（2026-10-17 01:27） | 36087 | 366 | 42 | 可学：版本 + 目标机器 + 命令，结构与第 3 条同族。BIR≈0.374%，低于 DFlash 那条，但仍明显高于舞台帖。 |

另：[Day-0 EmbeddingGemma 2](https://x.com/ggerganov/status/2107513582925853030) 27264 曝 / 174 藏，BIR≈0.638%；[异构设备上的 ggml RPC](https://x.com/ggerganov/status/2107891912640487514) 26626 曝 / 191 藏，BIR≈0.717%——技术能力贴比庆典贴更留得住。[GitHub Octoverse 上榜](https://x.com/ggerganov/status/2118019102757589069) 9129 曝只有 8 藏，B/L≈0.04，和 Windows 舞台是同一类。

## 4. 发帖节奏与产能

- 近 7 天无主帖，仅 2 条转帖；50 条跨约 50 天。
- 主帖+引用 : 回复 : 转帖 ≈ 10 : 13 : 27。看起来「勤奋」，其实大多数是转社区；可学部分集中在少数发布日。
- 高峰多在 21:00–03:00 Asia/Shanghai（与欧洲/美国工程时段更贴）。
- 产能来自版本和模型接入，不是每日选题。

## 5. 增长机制拆解

1. 互关 / 粉关比：约 252.3:1，关注仅 299，是典型的权威资产号。
2. 回复工时：有一些技术回复，不是涨粉手段。
3. 钩子话术：版本号、Day-0、目标硬件、可复制命令。没有提问式钓鱼。
4. 平台激励：有蓝标；深度说明放在 Hugging Face 博文和 llama.app，X 负责把人带过去。
5. 擦边 / 猎奇：无。
6. 跨平台导流：GitHub、Hugging Face、llama.app。
7. 其他：同一周的数据把「书签 ≠ 点赞」写得很清楚。Windows 舞台 730 赞 / 66 藏；DFlash 命令 833 赞 / 738 藏。赞看热闹，藏是要把命令留下。

## 6. 爆款与平帖对比

| | 爆款（该学的） | 平帖（更虚荣的高曝光） |
|--|------|------|
| 链接 | [DFlash 的 llama serve 命令](https://x.com/ggerganov/status/2107462737211056421) | [Windows 活动舞台](https://x.com/ggerganov/status/2107908265032229261) |
| 结构特征 | 谁该看 + 完整命令 + 依赖版本 | 祝贺 + 社区致谢 + 「软硬件走到一起」 |
| 情绪 / 数字 / 图 | 冷静、可执行；738 藏，B/L≈0.89 | 自豪、可围观；66 藏，B/L≈0.09 |
| 差异结论 | 曝光可以同量级（4.4 万 vs 3.6 万），**读者能不能把这一行贴进终端**，决定书签。v1.0.0 近 40 万曝是发行事件，学它的标题法，不要学它当日常节奏。 |

## 7. 可学习清单（3–5）

1. **发布写成「给谁 + 一行可复制的用法」** → 微李玩AI / LIS：不要只发「新版本上线」，写「如果你在用某某流程，这样打开 / 这样查」。命令或点击路径要完整。
2. **Day-0 支持用「今天就能下到」代替形容词** → AI 入企：模型或接口一到位，就给可访问的地址或仓库，少写「我们很兴奋」。
3. **里程碑和教程分开算账** → 内容：登上大会、上榜、被点名，那是信誉，不是收藏资产。教程用 BIR 看，庆典用曝光看，不要混成一条「爆了」。
4. **把工程压力写成可复查的博客** → 小程序 / 定制：像 CI 那条，说明用了什么（HF Buckets / Jobs）并链到博文，而不是说「我们优化了基建」。

## 8. 风险与不该学

- 限流 / 审核风险：低。
- 信任与品牌损耗：低。需要小心的是：没有同样体量的开源项目，却去模仿 v1.0.0 的庆典句式，会显得空。
- 与我们定位冲突点：近 7 天静默说明这号可以靠资产吃饭；微李玩AI 若也「有发布才说话」，需要先真的有可运行的东西。不要学转帖占比，学那 10 条主帖里的写法。

## 9. 对我们的行动建议

1. 本周一条产品更新只保留：适用对象 + 完整操作路径 + 去哪里验证（文档锚点或演示）。
2. 把最近一次「我们上线了某某能力」改写成命令或点击步骤，对照改前改后的收藏，而不是只看赞。
3. 庆典帖（签约、上台、媒体点名）单独发，不要和教程混在一条里冲淡书签。

## 10. 附录

- 原始数据：2026-11-28 ~09:15 Asia/Shanghai；get_users_by_usernames + get_users_posts 2 页（单页最高 25 条）+ 关键帖 get_posts_by_ids。数字取公开 public_metrics，时间已换算 Asia/Shanghai。BIR = 书签 / 曝光；B/L = 书签 / 赞。Windows 活动名称以原文 “todays Windows event” 为准，不臆造会议名。
- 关键链接：[github.com/ggerganov](https://github.com/ggerganov) · [ggml-org](https://github.com/ggml-org) · [llama.app](https://llama.app) · [v1.0.0 博文](https://huggingface.co/blog/ggml-org/llama-cpp-v1) · [CI 博文](https://huggingface.co/blog/ggml-org/llama-cpp-ci-buckets)
