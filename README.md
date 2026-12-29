# 青屿自然公园 · 观景步道

地图可视化·Visual Coding SVG 与动画·中等 · 版本 release2

## 使用
- 发题时只分发 brief.md 和 inputs 整个目录。reference 是完整参考成品，rubric.md 是逐项是非表。实测、反例和授权文件保留给验收方。
- 用 Node.js 22 在 reference 目录运行 `node serve.mjs`，Chromium 打开终端打印的地址。无需安装包、编译、数据库或联网。Ctrl+C 停止。也可双击 reference/index.html 预览。
- 自选复测需另备 SOURCES.md 所列测试工具。在项目根目录运行 `python -B -X utf8 verify.py run01 "Chromium可执行文件绝对路径"`。换新目录名 run02 并在命令末尾追加 --wrong 验证错误判据。输出目录必须不存在。截图对照用 DPR 1，字体环境变化可能影响抗锯齿。

## 逐项实测
1. 阅读 inputs/FIELD.md 与 survey.json。terrain.svg 是自绘等高线底图，reference/routes.svg 是带路径与站点的可编辑矢量图，reference/keyframes.md 列出 560 ms 的描画过程。index.html 内联分层地图，app.js 按开放里程选择路径。
2. 初始望湖台 278 m，松针径 350 m 加石阶岭 480 m，合计 830 m，末段坡度 +5.0%。点击封闭石阶岭，改用 600 m 缓坡支线，合计 950 m，末段 +4.0%。受限边与高亮交集 0。见 evidence/pass/normal.png 与 evidence/pass/detour.png。
3. 聚焦地图后按 Tab 走 A、B、C、D，实测到达距离 0、350、830、760 m，海拔 240、254、278、248 m。点击、方向键与键盘均同步更新站点和路线。仅无障碍与封路分别或叠加生效。动画未完成时快速切换，800 ms 后复查无过期路径。见 evidence/pass.log 的 keyboard、M 与 access flag。
4. 放大到 160% 后缩小到 140%，复位回 100% 和开放路线。390×844 窄屏滚动查看，聚焦跟随，选中标签完整可见，实测高 17 px（下限 14）。见 evidence/pass/zoom.png 与 evidence/pass/mobile.png。减弱动效直接完成。
5. evidence/negative.log 中把改道里程改判为 951 m，实际 950 m，目标断言判否并退出 1，见 evidence/negative/failure.png。

## 选题差异
区别于静态景点打点与按固定顺序播放的示意图，题目把有向边、封闭、通行资格与可达性联动。长度来自巡查表，坡度随实际入段变化，绕行与无障碍可分别验证。

## 客户五条验收对照

|序|核对内容|按文件复查|
|---|---|---|
|1|一道完整的「地图可视化·Visual Coding SVG 与动画·中等」题，四部分同目录|brief.md、inputs、reference、rubric.md|
|2|干净目录启动、逐项操作|evidence/build.json 为重建清单，evidence/design.json 固定原始输入。正向日志退出 0，浏览器拦截外网，只允许本机服务与本地文件，无运行错误|
|3|视觉、功能、定量判定|rubric.md 的 V/F/Q 编号对应上述实测，错误预期另跑退出 1|
|4|素材与授权覆盖训练、评测、改写|SOURCES.md 按路径记录工具、制作和权利范围|
|5|题型和差异|见选题差异与独立输入。数据为合成，仅用于本题|

## 复现口径
Windows 10、Node.js 22.23.1、Chromium 161.0.8219.4。正向与负向分开运行，evidence/pass.log 和 evidence/negative.log 保留命令、时间、环境、读数和退出码。证据目录中的失败图来自故意改错，正向未通过项为零。