# @enunomaduro（Nuno Maduro / Laravel）拆解

> 采集：2026-12-06 09:30 Asia/Shanghai｜指标来自 X 公开读取现场拉取，关键帖经 get_posts_by_ids 复核｜判定：**可学**（一行安装、可看完的教程视频；合影和感言作对照）｜映射：微李玩AI / AI入企（把 agent 接到现有渠道） / 偶发定制与 PHP 技术栈

## 0. 元信息

| 字段 | 内容 |
|------|------|
| 平台 | X |
| 链接 | [https://x.com/enunomaduro](https://x.com/enunomaduro) |
| 采集时间 | 2026-12-06 09:30 Asia/Shanghai |
| 显示名 / handle | nunomaduro / @enunomaduro |
| 开号时间 / 账号年龄 | 2013-06-01（约 13.5 年） |
| 粉丝 / 关注 / 帖量 | 69,675 / 444 / 38,905 |
| 蓝标 / 认证类型 | 是 / blue |
| 媒体数 / listed | 5,910 / 765 |
| 备注 | 粉关比约 156.9:1。地点 Portugal。Bio：Laravel staff software engineer；speaker、content creator、开源贡献者；创建了 Pest PHP、Pint、Pail、Larastan 等。主站漏斗是 [youtube.com/@nunomaduro](https://youtube.com/@nunomaduro)。近 7 天非常活跃。 |

## 1. 一句话定性

PHP 生态里少见的「先把可安装的下一步塞进帖里」：近窗收藏冠军是一条 6 分 47 秒的视频，文案只有三个词——「Rust isn't hard。」29,501 曝 / 277 藏，BIR≈0.939%。真正能迁到业务的，是另一条带 `composer create-project laravel/agent-kit my-agent` 的发布帖。对照是地方演讲合影和「我很幸运」——赞有了，没人存。

## 2. 人设与定位

- **Bio 承诺：** Laravel 全职工程师 + 讲师 + 内容创作者 + 开源作者。
- **时间线实际：** 近窗几乎全是 Laravel Rust / Agent Kit / Converse 的发布、教程和跟进。主帖密度高，同时大量短回复维持社区热度。人设和产品发布绑在一起，不是空讲感受。
- **目标受众：** Laravel / PHP 开发者，以及开始把 agent 接到 Slack、Telegram、GitHub、网页和 Teams 的团队。
- **差异点 / 人设钩子：** 他有 Pest、Pint 这些已经被装过的权威资产，所以「Rust isn't hard」不是鸡汤，后面是将近 7 分钟的视频（12,642 次播放）。发布 Agent Kit 时，正文中间就放一行 composer 命令和官方文档。
- **与 Bio 的错位（若有）：** 几乎没有。错位只在少数帖：社区感言和地方合影符合「speaker」人设，但对学习者是空卡路里。

## 3. 内容母题地图

| 母题 | 约占比 | 代表帖 | 互动摘要 |
|------|--------|--------|----------|
| 可看完的教程视频 | 高，收藏核心 | [Rust isn't hard.](https://x.com/enunomaduro/status/2128491822830006347) | 29,501 曝 / 543 赞 / 18 回复 / 277 藏，BIR≈0.939%，B/L≈0.51；视频 406.6 秒，12,642 次播放 |
| 可安装的产品发布 | 高，最可迁移 | [Laravel Agent Kit and Laravel Converse](https://x.com/enunomaduro/status/2127829518236680546) | 20,777 曝 / 149 赞 / 12 回复 / 50 藏，BIR≈0.241%；文档：[laravel.com/php/ai/agent-kit](https://laravel.com/php/ai/agent-kit) |
| 版本迭代 + 致谢贡献者 | 中 | [Converse v1.1.0 支持 Microsoft Teams](https://x.com/enunomaduro/status/2128874153117630556) | 11,326 曝 / 170 赞 / 12 回复 / 30 藏，BIR≈0.265% |
| 预告 / 征集下一集 | 中 | [Should I do episode 2?](https://x.com/enunomaduro/status/2128442022826737870) | 3,696 曝 / 67 赞 / 10 回复 / 10 藏，BIR≈0.271%；链到 YouTube |
| 现场感言 / 合影 | 低条数，虚荣 | [地方演讲，+55 devs](https://x.com/enunomaduro/status/2128836652537921632) | 4,621 曝 / 100 赞 / 1 回复 / 1 藏，BIR≈0.022% |

## 3.5 Top5 高互动帖（便于临摹）

从近采窗口主帖中按**阅读量（曝光）**取 Top5。

| # | 帖子 | 曝光 | 赞 | 回复 | 可学钩子 / 慎学 |
|---|------|------|----|------|-----------------|
| 1 | [Rust isn't hard.](https://x.com/enunomaduro/status/2128491822830006347)（2026-12-03 22:09） | 29,501 | 543 | 18 | 三个词的反常识标题，兑现是 6 分 47 秒的视频，不是鸡汤段落。277 藏，BIR≈0.939%。可学「短钩子 + 完整教程」，前提是视频真的带人入门。 |
| 2 | [Introducing: Laravel Agent Kit and Laravel Converse](https://x.com/enunomaduro/status/2127829518236680546)（2026-12-02 02:17） | 20,777 | 149 | 12 | 最可迁移：一句话是什么（starter kit + 把 agent 放到 Slack/Telegram/GitHub/网页）→ 一行 `composer create-project laravel/agent-kit my-agent` → 官方文档。50 藏，BIR≈0.241%。 |
| 3 | [Converse v1.1.0，现在支持 Microsoft Teams](https://x.com/enunomaduro/status/2128874153117630556)（2026-12-04 23:28） | 11,326 | 170 | 12 | 可学迭代话术：「一个 agent，渠道又多一个」+ 点名贡献者。比重新发明故事更稳。 |
| 4 | [Laravel Rust is finally here，入门视频](https://x.com/enunomaduro/status/2128156729753874445)（2026-12-02 23:57） | 8,306 | 51 | 4 | 有 YouTube 链接（[watch?v=oIwv8Pj-vUY](https://www.youtube.com/watch?v=oIwv8Pj-vUY)），但 9 藏、BIR≈0.108%，弱于「Rust isn't hard」那种反击式短标题。同样是视频，标题决定会不会被点开、被存。 |
| 5 | [Today, I'm going to dive deep into Laravel's Rust-powered #[Workflow]s](https://x.com/enunomaduro/status/2129193593374220535)（2026-12-05 20:38） | 5,398 | 73 | 4 | 预告体。5 藏，BIR≈0.093%。可作系列开头，但不能单独当交付；要在当天或次日补上步骤或视频。 |

## 4. 发帖节奏与产能

- 近 7 天（2026-11-29 09:00 至 12-06 09:30，Asia/Shanghai）：`from:enunomaduro -is:retweet` 连续两页仍未穷尽，至少 28 条，其中主帖至少 13、回复至少 15。第二页最旧一条在 2026-11-30 18:58 UTC（12-01 02:58 上海时间），说明 11-29 当天可能还有更多。
- 主帖 : 回复 在已见样本里大约 13:15，回复多为短致谢和社区互动，主帖才承载产品和教程。
- 「高频」同时靠内容产能和回复工时。主帖高峰多在欧洲下午到晚上，对应 Asia/Shanghai 的晚上到次日凌晨。

## 5. 增长机制拆解

逐条写「是否在用 + 证据」：

1. 互关 / 粉关比：粉关比约 156.9:1，健康。近窗没有互关话术。
2. 回复工时（串门）：大量短回复（thank you、yes yes），维持社区温度。可学「回复在场」，不必学每条都回。
3. 钩子话术：最强是反常识短句（Rust isn't hard）和可复制的一行命令。征集「要不要第二集」会拉回复，但收藏一般。
4. 平台激励：有蓝标；视频在 X 原生播放，同时导 YouTube。
5. 擦边 / 猎奇流量：无。
6. 跨平台导流：X → composer / 官方文档 / YouTube，漏斗清楚。
7. 其他：权威资产是已经被广泛安装的开源工具（Pest、Pint 等），所以新产品发布会被默认认真看一眼。

## 6. 爆款与平帖对比

| | 爆款 | 平帖 |
|--|------|------|
| 链接 | [Rust isn't hard.](https://x.com/enunomaduro/status/2128491822830006347) | [yesterday spoke in my local town, +55 devs](https://x.com/enunomaduro/status/2128836652537921632) |
| 结构特征 | 三词反击 + 完整视频 | 人数 + 两张合影 |
| 情绪 / 数字 / 图 | 29,501 曝 / 277 藏 / 1.26 万次播放 | 4,621 曝 / 100 赞 / 1 藏 |
| 差异结论 | 合影证明他在场，视频证明观众能学会。同一周还有 [i feel really lucky to be part of this community](https://x.com/enunomaduro/status/2128491126420279591)（3,608 曝 / 93 赞 / 0 藏）。感言和合影是人设维护，不是教学内容。 |

## 7. 可学习清单（3–5）

1. **发布正文里直接放一行可执行命令。** → 迁到 AI入企 / 偶发定制：不要只说「我们做了 agent 套件」，写 `composer create-project ...` 或一条可复制的启动命令，再链文档。用户维护的是 PHP 站点，这一条可以直接试。
2. **短钩子必须被完整教程兑现。** → 迁到微李玩AI：「LIS 对接没那么玄」这种标题，后面要有 5–8 分钟能跟做的步骤，不能停在金句。
3. **渠道迭代写成「同一个 agent，多一个入口」。** → 迁到院内沟通：先在一个渠道跑通，再宣布「现在也能进企业微信 / 邮件」，而不是每次都像新项目。
4. **点名贡献者。** → 内部或开源协作帖，点名比「感谢大家」更像真实项目。
5. **合影和幸运感言不要当主帖交付。** → 活动结束可以发，但不要指望它被收藏，也不要占掉教程位。

## 8. 风险与不该学

- 限流 / 审核风险：近窗未见。短标题如果没有视频或命令兑现，会变成空洞口号。
- 信任与品牌损耗：高频短回复看起来热络，用在客户场景里会显得忙而轻。
- 与我们定位冲突点：学命令、教程和渠道扩展，不学「我很幸运」和舞台合影当增长手段。

## 9. 对我们的行动建议

1. 本周为微李玩AI 或一个内部小工具写一条发布帖：三行说明 + 一行可复制命令 + 一个文档或录屏链接。
2. 选一个已有演示，改成「同一个助手，多一个渠道」（例如从网页到企业微信），只宣布新增入口。
3. 若做短视频，标题用反常识短句，片长控制在能看完的 6–8 分钟，并把步骤做完。

## 10. 附录

- 查询条件：`from:enunomaduro -is:retweet` 与 `-is:reply` 两次检索，start_time 分别为 2026-11-29T01:00:00Z（近 7 天）和 2026-11-01T00:00:00Z（主帖样本）；关键帖用 get_posts_by_ids 复核。
- 近 7 天条数为「至少」值：两页 28 条后仍有 next_token。
- 粉丝与 Bio：get_users_by_usernames，2026-12-06 09:30 Asia/Shanghai。
