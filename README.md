# JNUverse · 暨南大学番禺校区
**本地细化版 · 图书馆、双桥和湖岸**  |  Blender 5.3.1 + Unreal Engine 5.7

![双桥望向校园中轴](Axis.png)

[图书馆正面](Library.png) · [桥墩与湖岸](Bridge.png) · [宿舍近景](Residence.png) · [全校鸟瞰](Panyu.png)

## 桥上视角与本地细化依据

![从东桥望向图书馆](Approach.png)

- 直接核对番禺校区管委会[校园风光](https://panyu.jnu.edu.cn/40521/list.htm)中的[图书馆与桥灯](https://panyu.jnu.edu.cn/_upload/article/images/61/e8/1881977e4481a5078cd3f40bf4e8/9487373d-9c4e-401f-89ca-b83b48b01b99.jpg)。浅色大框、细竖窗、红褐色挑檐、右侧红字、浅色石栏与深色双头灯取自照片。七个开间、窗格间距、入口门扇、屋顶机房、灯具尺寸和花箱构造均为近似。
- [湖岸与红色雕塑](https://panyu.jnu.edu.cn/_upload/article/images/61/e8/1881977e4481a5078cd3f40bf4e8/e5013520-12af-42d6-94a3-24ec0d0a9ecd.jpg)用于观察树冠密度、沿岸绿带与雕塑向外展开的轮廓。树种、株数、座椅位置和雕塑杆件走向为示意。未复制照片或纹理。本次参考校方照片，下文视频时间点沿用上游记录，未重新逐帧核验。
- 山墙楼梯窗与远景 Mass 规划体块窗带是通用占位细节，不能据此认定建筑已建成。窗带采用贴墙单面网格。树冠、岸线、桥灯和立面随场景导出到 UE。天空渐变、草地与铺装程序材质、AgX 色彩处理仅在 Blender 生效。
- 使用 Blender 5.3.1 打开 Panyu.blend，默认相机为总览。在大纲中选择 View_Approach，在 3D 视图按 Ctrl + 小键盘 0 切换到桥上机位。原五台相机的位置、角度、焦距及正交比例保持不变。
- 本次导出从 100,762 增至 123,062 个三角形。运行 `blender -b --factory-startup --python-exit-code 1 -P check_blend.py` 重新打开模型，检查六台相机、关键构件、227 棵普通乔木树干基点与湖面轮廓，以及 Blender 和 UE 数据的三角形总数。检查不覆盖棕榈树、树冠相交或实际游戏帧率。

## 上游建模依据

| 公开实拍与时间点 | 在模型中的应用 |
| --- | --- |
| [阿Ci不二 · 2025 年 10 月](https://www.douyin.com/video/7564805566251257094) 00:03、00:08、00:15 | 中轴两侧教学楼、连廊、采光顶和草坪分段，调整楼体与步道间距。 |
| [xin航拍 · 2024 年 11 月](https://www.douyin.com/video/7436421138890181903) 00:18、01:01、01:16 | 白色拱门、图书馆竖向窗格和低露台、桥墩、花箱与驳岸。 |
| [陈小琳 · 2023 年 5 月](https://www.douyin.com/video/7236379259453885733) 00:06、00:14 | 校门铺装、横向道路和棕榈树列。 |
| [啊C · 新宿舍](https://www.douyin.com/video/7672917754143894129) 00:23 | 以画面中的色彩和开间为 T6、T7 设计阳台、空调机位、架空层和屋顶。未确认视频中的具体楼号。 |

桥面采用估算的抛物线纵坡，桥心高 3.445 m，桥心板底距水面约 2.86 m。图书馆采用估算的 30 m 主体和两座低层露台，题字仅为示意。T6、T7 的墙高沿用公示数据，顶部附加构件另计。校舍位置、植被、色彩、桥墩数量和建筑构造均未实测。湖面保留可行走碰撞。水面反射和微波纹仅用于 Blender 渲染，UE 仍使用纯色材质。

## 航拍画面对照

- [xin航拍 · 2023/08/12](https://www.bilibili.com/video/BV1bh4y1S7QT/?t=37) 的 00:37 可见两座带栏杆、花箱的桥和红色树形雕塑，远处有白色拱门。01:25 从反方向看清横向道路、分段草坪及两侧步道。取消了 v0.1 中广场上的误判楼块。
- [2023/07/01 航拍](https://www.bilibili.com/video/BV11h411A7Eg/) 开头是校外过街设施。校方资料可参看[时间里的暨大](https://zsb.jnu.edu.cn/2024/0911/c3563a820505/page.htm)和[115 周年宣传片](https://zsb.jnu.edu.cn/2022/0406/c3563a689007/page.htm)，本版未据这两部宣传片推断尺寸。
- [二期宿舍交付公告](https://jjc.jnu.edu.cn/2026/1027/c4802a865579/page.htm) 及配图用于区分建设年代、参考色调。航拍早于新宿舍交付。立面采用重复模块，未逐栋核验。红树、草坪艺术品及树木均为简化示意，未拷贝视频或照片。
- campus_axis.py 定义中轴坐标和桥面标高，detail.py 生成桥梁、景观和通用立面，facades.py 细化图书馆、教学楼和新宿舍。Data/campus.json 只包含底图，完整几何在 Panyu.blend 和 Data/scene.txt。UE 实机表现待核验。

![番禺校区规划体块预览](Panyu.png)

个人建模练习，与学校官方无关。以公开图纸推算空间关系，包含规划建筑。场景为平地，未核验竣工现状，不能用于导航或工程测量。

## 运行
- Windows 下安装 UE C++ 构建工具及 .NET Framework SDK（本机 UnrealBuildTool 提示需 4.6.0 或更高版本），双击 Play.cmd。引擎查找顺序为环境变量 JNU_UE_ROOT、仓库同级的 UE_5.7、当前盘根目录的 UE_5.7。首次启动自动编译。修改 C++ 后运行 Build.cmd。
- 使用运行时生成的几何体，编辑器打开空白 Entry 地图属正常情况，进入游戏后加载 Data/scene.txt。尚未打包。
- 1 俯瞰，2 到 4 切换到桥面、湖岸和北部宿舍区。WASD 移动，鼠标转向，Shift 加速，F 飞行或落地，Q 降低，E 升高。水面是可行走的占位平面。
- 运行 `python layout.py` 重算 Data/campus.json，再运行 `blender -b --factory-startup --python-exit-code 1 -P generate.py` 重建 Panyu.blend、上述六张 PNG 和 Data/scene.txt。也可以直接执行第二步读取已有 JSON。生成会覆盖同名输出，请把手工编辑另存。六台相机均保留在模型中。
- 重建题字默认使用 Windows 的 simkai.ttf。可用环境变量 `JNU_FONT` 指向本机中文 TTF 文件。缺少字体时跳过题字，已导出的模型和游戏数据不需要安装字体。
- 导出后运行 `python check_scene.py` 检查三角形、两座桥的纵坡、四处接岸点和 C++ 步行起点。该检查不模拟 UE 角色碰撞。更改桥梁参数后需同步更新 Campus.cpp 的 View 坐标，并重新执行 Build.cmd。

## 数据依据
- [广州市规划和自然资源局 2024 年 8772 号公示](https://ghzyj.gz.gov.cn/attachment/7/7638/7638834/9772735.pdf) 的 2048×1448 预览图，手工简化勾绘。按 210 m 约 137 px 换算，原点 (1250,730)。JSON 和 Blender 为东 X、北 Y、高 Z，单位米。UE 交换水平轴并换算到厘米。未作地理配准。
- [2024 年 4639 号公示](https://ghzyj.gz.gov.cn/attachment/7/7666/7666333/9876252.pdf) 标注 T6、T7 主体 16 层 59.9 m、侧翼 14 层 52.5 m。T6 和 T7 暖黄色墙面采用该高度，平面仍为近似。规划体块高度估算，体块数不等于楼栋数。道路宽度、桥面、球场与配色为示意。
- 后续核对 [校区地图](https://www.jnu.edu.cn/2569/list.htm)、[T9](https://ghzyj.gz.gov.cn/attachment/7/7642/7642327/9783925.pdf) 和 [教学科研 A 组团](https://ghzyj.gz.gov.cn/attachment/7/7719/7719582/9974655.pdf)。尚未引入 OSM、实景摄影和地形高程。

