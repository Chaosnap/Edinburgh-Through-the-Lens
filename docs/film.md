# 爱丁堡之花 · The Flowers of Edinburgh

[下载短片 · MP4](https://github.com/w1379/Edinburgh-Through-the-Lens/releases/download/v1.0.0/The.Flowers.of.Edinburgh.mp4)　·　[摄影与后期源码](../src/)

短片长 44 秒。桥上的第一眼朝向南面的旧城，镜头从路面抬向屋顶，又沿灯光转到两条陡巷。最后在一盏铸铁路灯旁回头看向北面的新城。桥与巷口相隔数百米，远处的尖塔刚好落在相近的画面位置。

本片、原创编曲和最终混音采用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans)。非商业转载、剪辑和改编无需另行询问。分享时请[注明作者、来源和许可](../README.md#许可与署名)，标明改动，并保留适用的[第三方署名](../THIRD_PARTY.md)。商业使用须另行取得授权。

## 剪辑表

帧号从 1 起算。画面是 1920 × 1080，逐行 24 fps，方形像素，BT.709。35 毫米相机等效焦距按 36 毫米横向感光面列出。运动中的景深由 Cycles 计算。

| 镜 | 起始秒 | 帧 | 毫米 | 画面与声音 |
| --- | ---: | ---: | ---: | --- |
| A | 0 | 1–120 | 62.6 | 从桥上向旧城推进。轮胎声、雨后滴水、圆号和提琴依次进入。 |
| B | 5 | 121–176 | 34 | 压低镜头，巴士掠过。焦点从车身与倒影转向 Market Street。 |
| C | 7.33 | 177–260 | 22.37 | 越过斑马线，顺着角塔往上看旗帜。 |
| D | 10.83 | 261–344 | 36.63 | 沿挑窗的石山花升到石板瓦上方。远处的王冠从屋脊后出现。 |
| E | 14.33 | 345–396 | 24 | 回到行人高度，绕过旧酒店的弧面转角。 |
| F | 16.50 | 397–474 | 31.5 | 顺着 Cockburn Street 上坡，从酒馆的金字前经过。 |
| G | 19.75 | 475–552 | 21.8 | 进入 Warriston’s Close，沿栏杆抬头。脚步落在石阶上。 |
| H | 23 | 553–604 | 21.37 | 跳到 Advocate’s Close 的暖色窗洞，乐队收小。 |
| I | 25.17 | 605–656 | 34.12 | 酒杯、木台与背光酒架。近焦移向玻璃后的灯，碰杯声靠近。 |
| J | 27.33 | 657–708 | 24.534 | 从露台另一侧下望，进入冷色的石墙和巷口。 |
| K | 29.50 | 709–760 | 26.39 | 从石窗升向圣吉尔斯教堂的王冠，钟响。 |
| L | 31.67 | 761–832 | 23.018 | 在亚当·斯密像前横移，教堂北侧和 Royal Mile 逐渐展开。 |
| M | 34.67 | 833–928 | 51.28 | 穿过拱廊，焦点离开巷灯，看见新城的司各特纪念碑。 |
| N | 38.67 | 929–1000 | 61 | 同一座塔留在画面里。回到桥上，铸铁路灯向右滑开。 |
| 片名 | 40.50 | 973–1056 | | 铜金蓟花与片名从最后一镜叠入，音乐落下，收回到水声。 |

全片采用 1,000 次独立的三维摄影。最后 28 帧开始溶入片尾，另有 56 帧图形收尾。剪辑点落在乐句转折处，镜头之间没有补帧。酒馆内景约两秒，门外与室内的视角使用相同空间。

## 配乐

旋律取自苏格兰传统舞曲 **The Flowers of Edinburgh**。参考 [John Chambers 记谱的 G 大调版本](https://abcnotation.com/tunePage?a=trillian.mit.edu%2F~jc%2Fmusic%2Fabc%2FScotland%2Freel%2FFlowersOfEdinburgh1_G4%2F0000)。为本片重新编写前奏、旋律变化、伴奏、打击声部和尾句。开头每小节用 30 帧，再逐步缩到 28、26 和 24 帧，结尾回到 26 帧。40 小节共 1,056 帧。

- 独奏小提琴与中音竖笛交替带出旋律，民谣竖琴、拨弦、低音弦乐、圆号和框鼓衬托。
- [完整电影混音](../sound/Edinburgh%20-%20Film%20Mix.wav) 为 48 kHz、24 位、双声道。每帧精确对应 2,000 个采样点。
- [混音脚本](../sound/mixdesk.py) 将乐队与环境声混合。运镜工程使用仓库内的最终混音。
- [乐谱逻辑](../sound/flowers.py) 和 [演奏器](../sound/strath.py) 记录装饰音、弓法、力度、调音、入拍偏移和混响。原片共记录 2,572 个演奏事件。

### 声音素材

器乐使用 Versilian Studios 的 [VCSL](https://github.com/sgossner/VCSL) 与 [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE) 开放单音采样，均为 CC0。采样清单与原始 Git 数据指纹保存在 [VCSL 记录](../sound/samples/VCSL.json) 和 [VSCO 记录](../sound/samples/VSCO-2-CE.json)，音高与起音分析在 [players.json](../sound/players.json)。

环境声由 [街景声轨脚本](../sound/streetsound.py) 重新剪切、变速、定位和混响。取自 BigSoundBank 的六条 CC0 录音包括 [酒吧人声](https://bigsoundbank.com/atmosphere-bar-2-s0480.html)、[轮胎经过湿路](https://bigsoundbank.com/truck-passage-on-a-wet-floor-s0574.html)、[石阶脚步](https://bigsoundbank.com/step-shoe-on-stone-staircase-s0606.html)、[杯底触桌](https://bigsoundbank.com/glass-placed-on-table-s1204.html)、[水面落雨](https://bigsoundbank.com/rain-on-puddle-s1290.html) 和 [碰杯](https://bigsoundbank.com/clink-of-glass-toast-1-s2886.html)。它们用于营造氛围，未在爱丁堡实地录音。地址、授权页与摘要保存在 [location](../sound/location/)。

## 影像与字幕

[实地与建模依据](survey.md) 列出了 OSM、苏格兰公共部门 LiDAR、实地影像及 Poly Haven 材质的来源。© OpenStreetMap contributors，依 [ODbL](https://www.openstreetmap.org/copyright) 使用。Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Contains Scottish Government data © Crown copyright. Contains OS data © Crown copyright and database right.

Calton 天空来自两张纯天空 HDRI，混合后的低云同时参与窗玻璃和湿地的反射。天气为创作设定。蓟花图案用 [曲线和刻线](../src/letterpress.py) 绘制。片尾使用 Cinzel 和 EB Garamond，字体授权随 [字库目录](../materials/type/) 保存。场景内的招牌、品牌和街名按当地环境制作。
