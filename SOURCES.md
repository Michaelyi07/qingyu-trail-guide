# 来源与授权记录

|项目|制作过程|归属|
|---|---|---|
|inputs/terrain.svg|独立设计虚构地形，以 Python 固定随机种子与组合波形绘制等高线、树群和湖岸。无在线瓦片|本项目自制|
|inputs/survey.json、FIELD.md|合成站点、坐标、海拔、无障碍状态和路段里程，手工定义贝塞尔路径，无真实轨迹|本项目自制|
|reference/routes.svg、index.html|将底图、路径和节点组成可编辑分层图与内联交互版，标记和公园图形均由 SVG 图元绘制|本项目自制|
|其余 reference、文字、verify.py 和 evidence|按真实项目流程独立设计与制作，Codex 用于编排数据、绘制脚本、网页实现、测试及审查。图像是本地场景的运行取样|本项目自制|

题面、自制输入、代码、参考成品和可授权记录允许客户用于 AI 模型训练、评测、改写加工、内部分析和改编造题。没有真实委托、生产数据、隐私、第三方地形或图标。系统字体仅运行时调用，不随包交付。

## 工具与许可
运行只需 [Node.js 22.23.1](https://github.com/nodejs/node/blob/v22.23.1/LICENSE) 的内置模块（Node 核心 MIT，所含组件见许可清单）和 [Chromium 161.0.8219.4](https://chromium.googlesource.com/chromium/src/+/main/LICENSE)（BSD 类及各组件许可）。可选取证工具为 [Python 3.13.3](https://docs.python.org/3/license.html)（PSF）、[Playwright Python 1.59.0](https://github.com/microsoft/playwright-python/blob/main/LICENSE)（Apache-2.0）、[Pillow 12.3.0](https://github.com/python-pillow/Pillow/blob/main/LICENSE)（HPND 系）。均为本机工具，不随包交付，也不由本项目再授权。链接仅供查阅，运行不访问。
