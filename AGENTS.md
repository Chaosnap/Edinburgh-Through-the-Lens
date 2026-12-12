# Edinburgh Through the Lens

## 两个工程共用的街区

按 [README](README.md) 从仓库根目录运行命令。使用普通 Python 3.12 准备数据，Blender 5.2 LTS 自带的 Python 负责组装。材质来自 [Poly Haven 清单](manifests/materials.json)，约 296 MiB。地图、裁切高程、街区字库和同步混音随源码提供。建议预留至少 3 GB 可写磁盘空间。影片后期缓存另计。

1. `python tools/assets.py fetch` 补齐缺失的贴图和天空。使用 `python tools/assets.py check` 可离线核验 SHA-256。已修改的素材会保留，移走后再补齐。
2. `python tools/build.py prepare` 先生成路床、地理索引和高程，再并发生成其他分区，最后合并立面风化图并计算车辆与行人的路径。默认同时运行三个分区，内存紧张时加 `--jobs 1`。首次准备需要几十秒至数分钟。
3. `python tools/build.py prints` 创建组照，`python tools/build.py reel` 创建运镜。两条命令都自动检查结果，遇到同名工程时停止。需要重新生成时先把上一次的工程另存到其他位置。
4. `python tools/build.py check --project prints` 或 `python tools/build.py check --project reel` 可分别复查。在组照工程上运行 `python tools/build.py preview --view 06` 可输出 25% 尺寸的 Cycles 校样。

## 几何和镜头

- [geography.py](src/geography.py) 把地图转换到本地米制坐标。01 脚下为 XY 原点，正 Y 朝真方位 165.35°，正 X 朝画面右侧。Z 是海拔。使用随库提供的 OSTN15 网格。更换地图或高程后，先移走 `survey/map.cache` 和 `cache` 再运行 prepare。
- [craft.py](src/craft.py) 的立面沿逆时针轮廓行进，正深度朝街道。改一个分区可单独运行对应脚本，例如 `python src/cockburn.py`。涉及立面雨痕时再运行 `python src/weather.py`。路床有改动时重新运行整个 prepare。
- [build.py](tools/build.py) 的 PARTS 给出组装顺序。[blend.py](src/blend.py) 读取本地生成的缓存，按集合构建网格、实例、字形和灯具。仅使用自己生成的缓存，其中包含 Python pickle 对象。
- [selection.json](manifests/selection.json) 记录七张精选照片的顺序、原片指纹和网页图路径。[Manifest.json](Edinburgh/Manifest.json) 记录全部 14 个印相机位的画幅、光圈和采样参数。相同数字在早期测绘相机中可能另有所指，以 Prints 场景编号为准。
- [分镜](src/itinerary.py) 控制 A 至 N 的运动区间与镜头参数。[choreography.py](src/choreography.py) 写入动画曲线。[timeline.py](src/timeline.py) 打包最终混音与镜头标记。

## 西侧远景

选用时在 prepare 后运行 `python src/mound.py`，然后用 `blender "Waverley Bridge - Prints.blend" -P src/western_skyline.py` 打开摄影工程。就地检查后另存副本。此步骤只给 01 场景补入花园西坡、国家美术馆、New College 与 Castle Rock 的简化实体远景。默认两个工程保持原片的几何。

## 影像输出

README 中的静帧和影片使用原制作环境的 NVIDIA DLSS 5 处理。普通重建和 F12 使用 Cycles。后期研究可读 [northlight.py](src/northlight.py)、[reprint.py](src/reprint.py)、[finish.py](src/finish.py) 和 [shutter.c](src/shutter.c)。原制作环境另有带审计清单的 BlenDLSS 2.6.1 目录（由 `ED_NGX` 指定）、OpenEXR、FFmpeg 和本地编译的快门库。仓库没有附带这些专用组件、母版或中间帧。剪辑与声音脚本保留原制作流程，重建两个三维工程无需重做配乐。

编辑后保留项目源码、来源说明与许可。生成的 .blend、渲染缓存、原参考摄影和本机配置都留在仓库外。
