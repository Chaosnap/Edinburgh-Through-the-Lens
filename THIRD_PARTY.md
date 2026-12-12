# 数据、素材与署名

## 街道与地形

- [OpenStreetMap](https://www.openstreetmap.org/#map=18/55.95092/-3.19078) © OpenStreetMap contributors. [ODbL 1.0](https://www.openstreetmap.org/copyright) · [License text](https://opendatacommons.org/licenses/odbl/1-0/). [town.osm](survey/town.osm) 是 2026 年 12 月 12 日提取的街区数据，按 ODbL 1.0 提供。保留坐标、对象编号、线段关系、车站标识和建模所需标签，移除了编辑者账号和其他无关字段。
- Scottish Public Sector LiDAR, NT27SE, Phase 5, 0.5 m. [Scottish Remote Sensing Portal](https://remotesensingdata.gov.scot/about) · [DSM](https://srsp-open-data.s3.eu-west-2.amazonaws.com/lidar/phase-5/dsm/27700/gridded/NT27SE_50CM_DSM_PHASE5.tif) · [DTM](https://srsp-open-data.s3.eu-west-2.amazonaws.com/lidar/phase-5/dtm/27700/gridded/NT27SE_50CM_DTM_PHASE5.tif). Contains Scottish Government data © Crown copyright. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). 两个 1800 × 1400 浮点数组为街区裁切，西侧补景单独重采样为一米间距。
- [OSTN15 conversion grid via PROJ](https://cdn.proj.org/uk_os_OSTN15_NTv2_OSGBtoETRS.tif). Contains OS data © Crown copyright and database right. [Grid metadata](https://cdn.proj.org/uk_os_README.txt).
- 取景参考来自 [@iangblack 的 Waverley Bridge 摄影](https://www.instagram.com/p/CxV4MAbIRqt/)。[建筑登记、地图、街景和实地照片](docs/survey.md) 供观察与校准使用。README 里的七张图片均为本项目三维渲染。店铺招牌与名称用于还原场景环境。

## 材质与字形

[Poly Haven](https://polyhaven.com/license) 的表面扫描与天空使用 CC0。每份素材的作者、来源、下载地址、字节数和 SHA-256 见[输入清单](manifests/materials.json)。材质下载器从原站获取文件。

[字库目录](materials/type/) 里的文件使用 SIL Open Font License 1.1。文件名为工程内部引用名，原字库版权与许可保存在对应的文本中。

| 字体 | 许可 |
| --- | --- |
| Pacifico | [Brush](materials/type/Brush-OFL.txt) |
| Cinzel | [Carved](materials/type/Carved-OFL.txt) |
| EB Garamond | [Roman](materials/type/Roman-OFL.txt) · [Italic](materials/type/Italic-OFL.txt) |
| Lato | [Light](materials/type/Light-OFL.txt) · [Sans](materials/type/Sans-OFL.txt) |
| Oswald | [Narrow](materials/type/Narrow-OFL.txt) |

## 配乐与影像

[影片和配乐说明](docs/film.md) 收录分镜、传统苏格兰舞曲 *The Flowers of Edinburgh* 的旋律来源及重新编配方式。器乐使用 Versilian Studios 的 [VCSL](https://github.com/sgossner/VCSL) 和 [VSCO 2 CE](https://github.com/sgossner/VSCO-2-CE) 单音采样。环境声使用 [BigSoundBank](https://bigsoundbank.com/) 的六条 CC0 录音，[清单](sound/location/) 含各录音的来源和摘要。

Blender、Cycles、FFmpeg、[BlenDLSS](https://github.com/ProdbyLGCY/BLENDLSS) 与 NVIDIA 组件独立提供。各依赖与第三方素材按各自条款使用。
