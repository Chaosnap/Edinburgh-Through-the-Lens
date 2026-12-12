# Waverley Bridge 拍摄机位核对

原图大概率摄于 **Waverley Bridge 北段，靠 Princes Street 一侧**。五个地标的最佳水平拟合点为 **55.95248°N，3.19205°W**，距桥北端与 Princes Street 的地图交点约 37 米。画幅中心真方位约 **165.4°**，即南偏东约 15°。此处至前景 Booking Office 约 80 米，至 Cockburn Street 两侧街角约 195–200 米，至 St Giles’ 王冠塔约 338 米。上述距离属于地理定位估计。Blender 中的 01 采用等效 107.6 毫米镜头和竖向移轴，其他机位沿街展开。

[01 · Waverley Bridge](gallery/01-waverley-bridge.webp)　·　[原摄影 @iangblack](https://www.instagram.com/p/CxV4MAbIRqt/)

## 位置如何确定

在去除截图界面的 1244 × 1553 画幅上读取下表的横坐标。按当地纬度将经纬度转换为东、北方向的米坐标，以水平针孔投影同时拟合观察点、中心方位和画幅焦距。中央王冠使用 OSM 单独标为 49 米高的交叉塔四角中心。旧 Cockburn Hotel 使用可定位的入口。右侧尖塔中心依据转角切面向建筑内侧估计。Booking Office 使用临桥长立面的两个端角，檐口出挑和原图遮挡均会影响读数。[OpenStreetMap 地图](https://www.openstreetmap.org/#map=18/55.95136/-3.19165) · [王冠塔](https://www.openstreetmap.org/way/1576188742) · [Booking Office](https://www.openstreetmap.org/way/377738789)

| 定位控制点 | 图像 x（px） | 纬度 N | 经度（东正西负） |
|---|---:|---:|---:|
| Booking Office 临桥立面近端 | 70 | 55.951818 | −3.191582 |
| 同一立面远端 | 164 | 55.951636 | −3.191491 |
| 旧 Cockburn Hotel 圆塔入口 | 435 | 55.950807 | −3.191136 |
| 对街八角尖塔轴线 | 920 | 55.950733 | −3.191444 |
| St Giles’ 王冠最上端 | 815 | 55.949516 | −3.190900 |

该组控制点的水平残差约为 0–4 像素，估计水平视角 **15.3°**。这是对当前裁切画幅的估计。截图缺少原始相机的 EXIF、传感器尺寸和裁切比例，无法恢复真实镜头焦距。相机离地高度也未独立测得。

为检验敏感性，给各地图控制点分别添加约 0.65–1.25 米的平面不确定度，并扰动图像读数，重拟合 200 次。保留位于桥面中心线约 8 米范围内的 188 个结果，中间 90% 落在 **55.95230–55.95271°N、3.19194–3.19222°W**，朝向 **164.3–166.1°**，水平视角 **13.2–17.7°**。这些界限描述匹配结果对标点变化的敏感程度，实际精度还受地图误差和建筑各层出挑影响。


[地图与建筑资料](survey.md) · [桥面街景](https://www.google.com/maps/@?api=1&map_action=pano&pano=Icchcb-P-ZtgmMrj9PguAQ&heading=165&pitch=4&fov=20)
