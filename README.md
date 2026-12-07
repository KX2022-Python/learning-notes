# 学习笔记站 notes.kxha.ccwu.cc
- 部署：~/workspace/deploy/learning-notes，wrangler deploy（Workers Static Assets 免费档，无 DO 绑定）
- 结构：public/index.html 首页目录；public/notes/<slug>/ 为各看板原样拷贝（含 assets 音频）
- slugs: purple-cow / delta-neutral / vcp / dotcom-bubble / market-crash（见证逆潮为 market-crash 内 #book 板块，首页单独一张卡直达）
- 更新某看板：从 ~/workspace/ts-spaces/<原slug>/ 重新 cp index.html + assets 后 redeploy
- DESIGN.md lint: errors 0；13 条 orphaned-tokens warning 已裁决——颜色令牌经首页 CSS 变量实际使用，非组件引用，保留。

## 待做队列（2026-11-28 用户派单）
前置：《见证逆潮》音频+读书笔记在崩盘侧聊收尾完成后开始。
1. 巴菲特+芒格 看板（源：沃伦·巴菲特和查尔斯·芒格的大脑，98→102 来源）——2026-12-04 用户拍板拆 7 块：①股东信（已上线，见下）②芒格思维课 ③原著五本逐本（聪明的投资者/证券分析/滚雪球/局外人/商业冒险）
   - ①巴菲特股东信板 DONE（2026-12-04）：专用笔记本《巴菲特股东信 · 学习板》52 封（1977–2024 全套＋Abel 2025＋巴菲特 2025/2026 三封），6 集音频（总 1:48）逐集验真；slug buffett-letters、首页 No.07、Space 审阅源 ba-fei-te-gu-dong-xin-jing-du；部署 e2c8e5fe、镜像 79b53ac。注：本板为自带主题系统的独立模板（非站内统一主题变量），prefers-color-scheme 块仅作用于未选主题时、无 11-29 式冲突，故未跑 fix-scheme；fab 与其 DOM 不兼容未注入；audio-bar 已注入。
2. 段永平 看板（源：段永平的大脑，4 来源）
3. 李录 看板（源：李录-全球价值投资与时代，7 来源）
规矩：格式/语音与既有看板一致（NotebookLM 深入探究双主持简中、从新手到精通分集、嵌入看板顶部）；先发用户审，同意后才上线本站。
后续候选清单见 stock_analysis/references/notebook-map.md（林奇/达里奥/ARK/宏观/高善文/定投/股票知识…），逐个做。
后续顺序（2026-11-28 用户同意）：三组人物之后接 林奇 → 达里奥 → 定投+股票知识（合并一块）。

## 国内镜像（2026-11-28）
- GitHub 公开仓库 KX2022-Python/learning-notes（main＋gh-pages 同内容），本地镜像目录 mirror/，git 直推（VM SSH 钥匙已加到用户 GitHub）。
- 可用入口：https://rawcdn.githack.com/KX2022-Python/learning-notes/main/index.html （HTML 正常渲染、音频 206 分段流式已验）
- 死路记录：jsDelivr 与 statically 对 .html 都回 text/plain（只适合喂音频/静态文件，不能当站点入口）；github.io 需用户在仓库 Settings→Pages 手动开启（gh-pages 分支已推，开启后地址 kx2022-python.github.io/learning-notes/）。
- 更新流程：public/ 改动 → cp 到 mirror/ → **去敏扫描（AGENTS 铁律）** → commit/push。

## 拆分记录（2026-11-28 晚，用户指令）
- 《见证逆潮 · 全书读书笔记》已从崩盘看板第 09 节整节切出，独立为 notes/witness-nichao/（7 集音频＋6 小节笔记，独立页头/目录/事实栏）；崩盘看板回归 6 集，来源节（原第 10 节）按用户要求未动。首页新增 No.06 卡（逆），崩盘卡文案已去掉读书笔记部分。
- 注意：ts-spaces 里的崩盘 artifact 源仍是合并版；若日后从源重拷崩盘看板，需重做本拆分。

## 格式统一（2026-11-28 深夜，用户指令）
- 6 块看板已统一为 witness-nichao 模板格式：页头（eyebrow/h1/副题/一句话定义/factbar/note）＋左目录（可折叠＋当前节高亮）＋章节编号＋手机悬浮目录钮（tools/fab.html 注入，目录滑出视口才出现，底部面板点节即跳并自动收起）。
- 教训：拆分脚本曾用 find('</p>') 处理无 <p> 的页脚导致两块看板文件尾部截断、脚本全失——改文件尾结构时必须断言 </html> 结尾与 script 计数。
- 各看板改造前备份：notes/*/index.html.bak-preunify（仅本地部署目录，不上线——注意 public/ 内文件都会被部署，备份已在部署后移出，见下）。

## 2026-11-29 系统深色模式冲突修复（重要）
- 根因：各看板原始 CSS 内含 `@media (prefers-color-scheme: dark)` 块，跟随**设备系统**深色模式翻转变量/组件，与本站主题系统（data-theme）双头管理 → 系统深色+站点浅色主题时出现「浅色页里深色块、深字深底看不清」，桌面/手机同病（用户 11:44「格式崩塌」与 11:47「深色块」为同一根因）。
- 修法：`tools/fix-scheme.py`——摘除全部 prefers-color-scheme 块；其中看板专有变量（标准 31 个主题变量除外）的深色值与组件规则，改挂到本站深色主题（ocean/nebula/cocoa）下保存为 `<style id="ln-scheme-fix">`；专有变量深色值留档 `tools/scheme-dark/<slug>.json` 供重跑。主页自身的同类块已整段删除（变量全归主题系统）。
- 附带：delta-neutral 版式归一（侧栏 288px/gap 0 → 13rem/2.75rem，与其余 5 板一致），规则在其 ln-scheme-fix 尾部。
- 新看板接入时必须跑 fix-scheme.py（源看板都带系统深色块）。

## 2026-11-29 桌面端「正文被挤到目录下方」根因与修复（重要）
- 现象：桌面端每节标题在右栏、正文却全宽掉到目录下方（紫牛最明显）。用户 11:51 首报、12:12 截图实锤；中途两轮浏览器代检误报「正常」（只看标题/主栏框、没量正文归属），教训在下。
- 根因：格式统一变换时在每个 sec-head 后多写了一个 `</div>`。HTML 解析器遇到它会连带关掉 `<section>`、`<main>`、`.layout`，于是每节只有标题留在正文栏内，其余内容全部被逐出到整页宽度。原稿（ts-spaces）无此问题，为变换引入。
- 修复：`tools/fix-stray-div.py`（栈式扫描，只删「会提前关闭 main/section 的毒 `</div>`」）——紫牛删 14、VCP 删 2、泡沫删 7、Delta 删 1；另删 Delta 正文内一个游离的 `<div class="layout">` 开标签、紫牛/泡沫各 1 个无 h2 的 sec-head 残片。修复前后正文文字逐字一致（已比对）。部署 7067ddf1／镜像 feeb82f。
- **验收新规（本课换来的）**：看板改动后必须跑「归属检查」——每节的段落须实测在 `.layout main` 之内（`~/workspace/.tools/test-contain.mjs`），不许只量 main 的框或只看标题位置。截图同理：要截到正文段落与目录同屏。

## 2026-11-29 手机端表格卡片化（用户指令）
- 问题：Delta 等看板的对比表在手机上宽达 2000px+，靠横滑根本读不了（18 张表，2–7 列，无合并格）。
- 方案（≤880px 才生效，桌面端表格原样不动）：表格行转卡片——首列作卡片标题，其余每格按「列名（小字）＋值」上下排；列名由脚本从表头自动抄到每个单元格（data-label），表头行隐藏。实现：`tools/board-fix.html` 手机段规则改卡片式＋`tools/theme-body.html` 包表脚本加打标。已验：Delta/VCP/紫牛手机端无横向溢出、卡片与标签正确，桌面端表格与主题面板无回归。部署 1289db6f／镜像 a09b635。

## 2026-11-29 吸底迷你播放条＋选集＋续播记忆（用户指令，Neon 评审 Top 3）

- 做法：5 块带音频看板（witness 7 集、crash 6 集、vcp 5 集、purple 5 集、delta 5 集）各在 `</body>` 前注入同一份 `<style>`＋`<script>`（`tools/audio-bar.html`，652 行，供新看板复用）。开始播放后底部升起播放条：集名、播放/暂停、上一集/下一集、可拖进度＋时长、选集钮（列全本板集数、点哪集播哪集）、关闭钮（停播并隐藏）；一集播完自动接下一集，末集播完显示「已播完」；localStorage 按 `ln-pos:<slug>:<序号>` 存进度，刷新后重播从存档点续播（存档 ≤5s 或距末尾 <10s 时不跳）。只用主题变量，6 套主题均可读；条可见时 body 自动垫高、不遮正文；z-index 80 且挂在目录抽屉节点之前，抽屉打开时压在条之上。
- 注意（实查纠正任务书）：只有 delta-neutral 的 `<audio>` 带 aria-label，其余 4 板标题取 `.ep-no/.ep-num`＋`.ep-title`；witness 的音频在 `<section id="book">` 下、无 `#audio`。新看板标题提取按此级联口径。
- 防竞态：模块给本页 `<audio>` 实例加了 `load()` 守卫——播放/已加载/已有进度时忽略既有预加载脚本的重复 `load()` 调用，否则刷新续播会被打断归零；未加载音频完全透传。
- 验货（真实 .m4a＋Range 服务，桌面＋390px 手机，JS 报错 0）：选集切换、拖进度（50%→517.2/1033.0s）、续播（存 31.1s→从 32.2s 起）、连播、末集徽标、ocean 对比度 10.69:1、手机无溢出且目录标不重叠、归属检查 6 板全过、vcp 计算器默认值与 P0 一致。Decision 1 通过（附两项已说明偏差：aria-label 口径为任务书笔误、load() 守卫为计划外防竞态措施）。
- 部署 15e7afb1／镜像 17fb7d2。镜像推送注意：mirror 本地只有 main 分支（无本地 gh-pages），推 gh-pages 用 `git push origin main:gh-pages`。

## 镜像同步事故教训（2026-12-04）
- rsync -a --delete public/ mirror/ 会连 mirror/.git 一起删（public 无 .git）。同步必须加 --exclude='.git'，或不用 --delete。恢复靠 git init＋fetch origin＋reset --hard（未跟踪文件会保留、已跟踪文件回退到远端版，须再 rsync 一次对齐）。git 操作须 HOME=/home/hatch 且 GIT_SSH_COMMAND 带 -i /home/hatch/.ssh/id_ed25519。

## 2026-12-05 整站改版：Top 5 否决 → Print Gallery 单原型高保真重制
- Neon Top 5 方案（2026-12-05 01:50 交付，提案厅 Space `xue-xi-bi-ji-gai-ban-ti-an-ting`，pitch-1..5.html）被用户否决，理由六条（用户亲验）：①卡通人像无特征、非真人写真；②全馆索引拿巴菲特背景套全部书（串台）；③五套均不及 motionsites 惊艳（纯 CSS/SVG 拼形状、无真图）；④内容页是播客摘要、非真实精读，且有排版溢出；⑤弧形长廊没做出来（只剩选书转盘）；⑥首页播放器塞角落、停止不归位，且首页有播放器就没人进内容页。另：走查视频因用户已亲验 demo 而取消（重录子代理已停）。
- 用户 2026-12-05 07:56 拍板：**按 Print Gallery 单原型高保真重制**（单原型单精髓不拼盘；首页无播放器；动画必须闭环）。执行改由 Muse 本人（不再经 Neon）。
- 素材（~/workspace/notes-print-gallery/web/，逐张目验通过）：7 封面 cover-<slug>.webp（编辑部版画风）＋6 气氛图 atmo-<slug>.webp＋巴菲特/芒格股东大会真人写真 buffett-photo.webp（桌面 1600w）/buffett-photo-m.webp（手机 900w，暖调暗角处理；写真左巴菲特、右芒格——旧 REDESIGN.md 写的"左芒格右巴菲特"是错的）。音频沿用现站真文件（notes.kxha.ccwu.cc/notes/buffett-letters/assets/ep1..6.m4a，6 集均 200）。
- 交付物：Space「学习笔记 · 画廊」slug `xue-xi-bi-ji-hua-lang`（源 ~/workspace/ts-spaces/xue-xi-bi-ji-hua-lang/，15 个素材已拷入 assets/）。自验（headless，390/1285）：首页铭文完整可读、弧墙＋气氛切换正常、索引中性深底无串台、巴菲特内容页 8 章＋6 集真音频在位、双端零溢出零控制台错误。**状态：待用户上手裁决；未部署到真站首页，部署须等他点头。**

## 2026-12-07 整站改版上线：长廊首页 + 全板新阅读序（用户拍板）
- 首页换成 Neon 按 Print Gallery 原 prompt（25,562 字全文存 ~/workspace/notes-print-gallery/prompt-print-gallery.md）做的 three.js 环形长廊（Space 定版 `xue-xi-bi-ji-hua-lang-neon-xiu-zheng-ban` 的 index.html + assets/ 16 文件含本地 three.min.js）。生产补丁：`openBookDetail()` 开头改为 `location.href='/notes/'+slug+'/'` 直跳真实板页（长廊内嵌详情页整段弃用）；聚焦态「打开精读」、LIST 卡片、顶部导航三条入口都走此函数，已逐条线上实测。
- 内容页定版模板（竞赛 mock-1 展册版为底，用户 2026-12-07 选定）：阅读序＝导读→音频导览→正文章节→来源；目录含音频条目；音频区删繁就简（删导语段与逐集来源小字，只留集数/标题/时长/播放）；续读卡（书签+进度+续听，localStorage 按板前缀）；常驻回顶按钮；巴菲特板另有导读内「九个节点」默认折叠。
- 各板导读映射：巴菲特＝新手阅读路线（原 s8 前置）；Delta＝小白理性上手路线图（原 s11 前置）；VCP＝结论先行（原位）；紫牛＝结论·5 条可操作要点（前置）；透视崩盘＝左侧预警检查清单（前置，ep6 交叉引用已同步改「对应第 07 节与导读」）；互联网泡沫＝落点（前置，本板无音频、无续听钮）；见证逆潮＝全书骨架（书内第 1 节前置，音频块包 #audio 置其后，sec-sub 已改写）。
- 施工：巴菲特板＝contest mock-final 整体替换（存储前缀改 ln-buffett:）；其余节型板走 build-board.py（配置驱动：重排/重编号/目录重建/音频瘦身/fx 注入），见证逆潮走 build-witness.py。旧版备份在 backups-20261207/。部署 Version：首页+巴菲特 fedc48f2、Delta 47c8e98a、四板 8f5f4f85、见证逆潮 f9d29c8e；镜像已同步（去敏扫描净）。
- 线上验收（真实公网地址、手机 412＋桌面 1285）：长廊画布/漫步/LIST 卡片直达/聚焦打开精读三入口、7 板阅读序与续读卡、Delta 与 VCP 与见证逆潮续听实播、目录折叠增宽、见证逆潮手机目录 sheet（运行时克隆 tocNav，含导读/音频导览）、回顶、双端零溢出零报错、系统暗色不覆盖站内主题——全过。待用户真机最终确认。

### 2026-12-07 晚 · 去统计家具＋暗色重调（用户当面纠正）
- 原则：页面不放生产统计（那是助理的统计小本本，用户只需要拿来能用）。已清：首页列表标题「全部 7 块展板」→「全馆索引」、副题改「点击封面进入精读」、顶部「7 块学习板」计数丸删除、长廊字幕分母「01 / 07」→「01」；五板 factbar 的结构/进度格删除（Delta/紫牛「全页结构」、泡沫「复盘结构」、崩盘/见证逆潮「深挖进度」），factbar 栅格改 3 列；崩盘/见证逆潮 hero-en 的「NotebookLM 深挖…」制造信息删净。来源节里的方法说明（如「不是逐字稿、数字为谈话口径」）属来源交代，保留。
- 暗色重调（亮色主题一概未动）：六板三套暗色 ocean/nebula/cocoa 全部换成低饱和展厅夜色——ocean 冷灰 #22252A、nebula 灰紫 #262329、cocoa 暖褐 #262019，语义色同步降饱和（good 鼠尾草 #7FA98C、warn 赭黄 #C2A356、bad 砖红 #C0786B）；主题色板钮与 SOLID 映射同步。巴菲特板「夜展」换暖炭展厅夜 #201D1A、accent 降为沉砂 #C9BBA3。施工脚本 fix-hygiene-dark.py，部署 aaa4c920，公网截图验过（Delta 紫夜/可可、巴菲特夜展、首页索引）。
