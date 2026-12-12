# 从桥梁到山脊

这是一套外部街景模型。摄影作品、全景和 Google Earth 用于观察角度和建筑特征，不作为模型纹理。地理数据和材质源分列如下。

## 空间与高程

- 道路中心线、建筑外轮廓、桥梁、站房与部分出入口来自 [OpenStreetMap](https://www.openstreetmap.org/#map=18/55.95092/-3.19078)。© OpenStreetMap contributors，数据依 [ODbL 1.0](https://www.openstreetmap.org/copyright) 使用。2026-12-12 提取的地图在 survey/town.osm 内，发布版保留几何、必要标签和来源信息，省略编辑者资料与联系字段。
- 地表与地形采用 [Scottish Remote Sensing Portal](https://remotesensingdata.gov.scot/about) 的 Scottish Public Sector LiDAR，NT27SE，Phase 5，0.5 m 分辨率。[DSM](https://srsp-open-data.s3.eu-west-2.amazonaws.com/lidar/phase-5/dsm/27700/gridded/NT27SE_50CM_DSM_PHASE5.tif) 提供屋顶和路面检查点，[DTM](https://srsp-open-data.s3.eu-west-2.amazonaws.com/lidar/phase-5/dtm/27700/gridded/NT27SE_50CM_DTM_PHASE5.tif) 辅助重建街坡。Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)。Contains Scottish Government data © Crown copyright. 早期 Phase 3 在这一小区没有有效覆盖，未参与建模。
- WGS84 转英国国家格网使用 [PROJ OSTN15](https://cdn.proj.org/uk_os_OSTN15_NTv2_OSGBtoETRS.tif)。Contains OS data © Crown copyright and database right. 以英国国家格网 E 325661.591、N 673914.507 为本地原点，正 Y 指向真方位 165.35°，Z 保留海拔米数。摄影机位来自 [五点拟合](camera.md)。@iangblack 的 [摄影作品](https://www.instagram.com/p/CxV4MAbIRqt/) 只供取景和色调比对。原始 EXIF 缺失。
- 沿桥面、Market Street、Cockburn Street 与 Royal Mile 取控制高程。桥北约 63.8 米，桥中约 59.7 米，路口约 60.8 米，Cockburn Street 顶约 80 米，教堂前约 87 米。模型对路拱、减速区、桥底、上跨道路与人行过渡做了平滑和重构。激光数据用于定标，建筑由几何建模产生。

## 实地影像与建筑资料

[Google Earth 老城斜视图](https://earth.google.com/web/@55.95085,-3.19132,65a,410d,35y,161h,48t,0r) 用来辨认屋脊、站棚、铁轨、内院和街口。核对了 [Waverley Bridge 街景](https://www.google.com/maps/@?api=1&map_action=pano&pano=Icchcb-P-ZtgmMrj9PguAQ&heading=165&pitch=4&fov=20)、[Market Street 路口全景](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=55.9508872%2C-3.1912755&heading=163&pitch=14&fov=90)（Maria Rosaria Sannino，2022 年 10 月）和 [市政厅北侧](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=55.9505392%2C-3.1907884&heading=105&pitch=15&fov=90)（Tom Clive，2017 年 10 月）。不同年份的招牌和路面布置有差异，场景没有指定某一天。

| 位置 | 参考特征 | 资料 |
| --- | --- | --- |
| 桥与车站 | 跨线桥、玻璃折棚、坡道、原包裹房和路口圆弧店面 | [LB30270](https://portal.historicenvironment.scot/designation/LB30270) · [LB52352](https://portal.historicenvironment.scot/designation/LB52352) |
| Cockburn Street 1 号 | 圆入口、挑出的方形阁楼、扭曲穹帽与成组窗 | [LB28569](https://portal.historicenvironment.scot/designation/LB28569) |
| 2–4 与 6 号 | 八面尖塔、锥塔、带阶状山花的内弯立面 | [LB30085](https://portal.historicenvironment.scot/designation/LB30085) · [LB30086](https://portal.historicenvironment.scot/designation/LB30086) · [街角照片](https://everythingedinburgh.com/edinburgh-old-town-hotels/) |
| 5–29 号 | 阁楼窗、商铺、挑窗与连贯腰线 | [LB28570](https://portal.historicenvironment.scot/designation/LB28570) 至 [LB28577](https://portal.historicenvironment.scot/designation/LB28577) · [Murray Orr 咖啡馆](https://www.murrayorr.com/the-milkman) · [Scott Andrew Bird 酒馆](https://www.scottbirdphotography.com/Local-History/Edinburgh/Cockburn-St-Edinburgh/i-6Kvj7ff) |
| 上坡段 | 转角塔、成组山墙与商店 | [LB30087](https://portal.historicenvironment.scot/designation/LB30087) 至 [LB30094](https://portal.historicenvironment.scot/designation/LB30094) · [LB28578](https://portal.historicenvironment.scot/designation/LB28578) · [Edinburgh Expert 街景](https://www.edinburghexpert.com/blog/a-brief-history-of-cockburn-street-edinburgh) |
| City Chambers 与巷道 | 北翼眼窗与壁柱、石阶、现代金属和玻璃加建 | [LB17597](https://portal.historicenvironment.scot/designation/LB17597) · [Warriston’s Close](https://raingod.com/photos/europe/uk/lothian/edinburgh/warristons-close/) · [Advocate’s Close](https://www.edinburgharchitecture.co.uk/advocates-close-completion) |
| 市政厅内院、旧报社和重建区 | 马与骑手、窗间浅浮雕、挑出的铜盒、改造前后关系 | [LB27855](https://portal.historicenvironment.scot/designation/LB27855) · [PMSA Edinburgh](https://i.rcahms.gov.uk/canmore-pdf/WP00000424.pdf) · [BD 2014](https://www.bdonline.co.uk/morgan-mcdonnell-scoops-doolan-prize-for-edinburgh-scheme/5071949.article) |
| High Street 343–363 号 | 北面两道山墙、狭长的翼楼、地面两处拱道 | [LB29050](https://portal.historicenvironment.scot/designation/LB29050) · [巷道照片](https://www.aperturetours.com/blog/the-closes-along-edinburghs-royal-mile) · [从廊下望北](https://hiddenscotland-gallery.ams3.cdn.digitaloceanspaces.com/wp/2020/05/AdvocatesClose2of2-1-683x1024.jpg) |
| High Street 367–381 号、3 Advocate’s Close | 两种层高和柱式、折角山墙、弧形窗饰及铭文 | [LB29052](https://portal.historicenvironment.scot/designation/LB29052) · [LB29053](https://portal.historicenvironment.scot/designation/LB29053) · [酒铺照片](https://whiskycyclist.weebly.com/uploads/7/6/7/4/7674573/82013_orig.jpg) |
| 不同天气下的空间关系 | 大厦层叠的程度和台阶上的仰角 | [VisitScotland](https://www.visitscotland.com/binaries/content/gallery/visitscotland/cms-images/2025/09/04/view-of-old-town-from-waverley-bridge.jpg) · [Film Edinburgh](https://www.filmedinburgh.org/dyn/orig/32936/WarristonClose_01.jpg) · [Cockburn Street 街口](https://en-academic.com/pictures/enwiki/70/Foot_of_Cockburn_Street%2C_Edinburgh.jpg) |
| 街角和店内视线 | 印刷体、窗扇格数、屋顶和遮雨篷 | [咖啡店](https://www.wandersomewhere.com/travel/edinburgh-cafes) · [唱片店](https://www.thevinylfactory.com/features/worlds-best-record-shops-089-underground-solushn-edinburgh) · [酒馆立面](https://www.rexby.com/TartanViking/ttd/vibrant-edinburgh-street) · [Ecco Vino](https://www.tripadvisor.com/Restaurant_Review-g186525-d732347-Reviews-Ecco_Vino-Edinburgh_Scotland.html) |
| Craig’s Close 及坡道远景 | 两侧的圆转方角楼、弯道处挑窗、酒店双山花和帽楼 | [The Inn Place](https://www.placehotels.co.uk/the-inn) · [旧衣店](https://www.editours.uk/edi-blog/edinburgh-on-a-budget-shopping) · [LB30079](https://portal.historicenvironment.scot/designation/LB30079) 至 [LB30084](https://portal.historicenvironment.scot/designation/LB30084) · [LB49064](https://portal.historicenvironment.scot/designation/LB49064) |

### 取舍

以摄影机移动中可见的外景为界。Stills 以外保留透视和遮挡所需的街屋，转入房屋背后的未知部分简化。店铺按多个年份照片重建，橱窗内容、家具、价目表和无法辨识的文字为场景设计。参考照片不进入几何、窗户、纹理或远景。手写字使用 [Pacifico](https://github.com/googlefonts/Pacifico) 的开放字体。

### 雨后街道

| 内容 | 依据 | 表现 |
| --- | --- | --- |
| 两个方向的视线 | [向王子街看](https://unsplash.com/photos/cars-parked-on-street-near-buildings-during-daytime-RMgt8Re0w1Y) · [南向桥景](https://mindtrip.ai/attraction/edinburgh-scotland/waverley-bridge/at-96rDgVzT) | 自行车架、路肩和桥面接口，估计路缘边的反光范围。 |
| 柏油、石板和花岗岩 | [Poly Haven 沥青](https://polyhaven.com/a/asphalt_02) · [表面颗粒](https://polyhaven.com/a/gravel_concrete_04) · [板面](https://polyhaven.com/a/concrete_floor_02) | 以 CC0 扫描补充毫米级骨料与起伏。可见石块、破角、坡度、车道线、铁件和积水分开建模。 |
| 水与修补 | 南向参考照片以及街景中的磨耗关系 | 补丁、井位、施工斗和干湿边缘按画面推断。它们不能用于工程定位。 |

### 从铁路上方看到的屋顶

| 校核对象 | 实地资料 | 限制 |
| --- | --- | --- |
| 市政厅和旅馆 | [桥上角度](https://x.com/edinburgh/status/1709954145191350641) · [较低的桥上机位](https://uk.pinterest.com/pin/veronica-on-instagram-your-edinburgh-journey-starts-here-at-waverley-bridge-old-town-or-new-town-where-does-your-adventure-begin-edinburgh-travel-t-in-2025--114067803057560787/) · [Motel One 外景](https://www.motel-one.com/en/hotels/edinburgh/hotel-edinburgh-royal/) | 灰泥损坏的具体轮廓、打底层和室内灯位均按同类材料与目视明暗建造。白旗使用示意织纹。 |
| 市政厅立面 | [PMSA 石雕记录](https://i.rcahms.gov.uk/canmore-pdf/WP00000424.pdf) · [HES LB17597](https://portal.historicenvironment.scot/designation/LB17597) | 可见站立和坐姿雕像、城堡盾纹、螺旋和植物纹样。雕像为简化衣褶与手势，未复制真人或进行扫描。 |
| 路口前排 | [Cockburn Hotel 保护资料](https://portal.historicenvironment.scot/designation/LB28569) · [雨后弯道](https://en-academic.com/dic.nsf/enwiki/11557849) | 新旧视角和不同天气下的石材明暗采用综合判断。 |

### 冬日短晴与下山的逆向视角

[沿拱廊看纪念碑](https://www.aperturetours.com/blog/photography-101-framing) 和 [日间巷灯、屋面与台阶的关系](https://dynamic-media-cdn.tripadvisor.com/media/photo-o/31/27/74/0e/caption.jpg?h=1100&s=1&w=1100) 用于推算灯钩向外伸出的距离、踏步反光与纪念碑的高低。各年改造的房顶、巷道中的灯具和灯光状态存在差异。广场雨后反射也参考了 [St Giles 的实拍记录](https://note.com/htmf/n/n7414f7a36f57)。

照明与反射采用 Poly Haven 的两张 CC0 纯天空 HDRI，[Overcast Soil](https://polyhaven.com/a/overcast_soil_puresky) 和 [Citrus Orchard Road](https://polyhaven.com/a/citrus_orchard_road_puresky)，各自旋转、混合后对相机可见光作高光调整。云层取艺术化天气组合。站前、地标和天际线均为网格。

成像使用 [BlenDLSS](https://github.com/ProdbyLGCY/BLENDLSS) 的独立工作副本，版本 2.6.1。本工程只引用机器上已校验的插件，不随工程分发插件和 NVIDIA 二进制。
