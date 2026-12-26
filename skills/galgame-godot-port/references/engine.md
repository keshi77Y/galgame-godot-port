# Godot 运行端实施要点

先定位 `project.godot`、主场景、Autoload、输入映射、渲染与拉伸设置、资源导入规则、导出预设及工程指定的 Godot 版本。先画出谁持有剧情位置、控件、异步任务和音频。沿用已有职责，避免在每个场景再创建一套全局状态。

## 事件与场景

1. 选取包含等待、换层和分支的一段。在控制器内区分推进到下一句、等待动画、等待输入与阻塞在选择。以稳定事件 ID 和局部位置保存游标。等待回调只消费一次。
2. 给当前场景分配递增的世代号。读档或跳转时先停旧计时器、断开旧信号并递增世代。旧任务完成时校验世代再应用，避免将旧立绘覆盖新场景。
3. 以角色槽位、层级、锚点、裁切、混合方式和时间参数重建画面。先用固定时间求值比对关键帧，再接入 AnimationPlayer 或 Tween。恢复过程中区分持续音轨与只响一次的提示。
4. 存档记录逻辑状态、资源标识、局部时钟、解锁策略与格式版本。恢复时先回填状态再开放交互。摄像机和纹理节点从标识重建。对旧档迁移、损坏档、写入中断及重复加载分别设例。

### 区分一次触发和持续播放

给每次触发记录所属事件、播放实例和结束状态。每条音轨单独判定循环与停止条件，允许有依据的环境声跨页。连续两次使用同一素材也可能是两次独立触发。先等到尾端检查回绕，再重新进入并提前翻页，检查无后续指令时的残留。恢复旧档前，核对游标所属事件、有效范围与播完标记。详见[长音效复现](wanakuri-g1.md)。

## UI 与输入

- 对交互控件检查焦点、锚点、可见性、层叠与 `mouse_filter`。在 `Control._gui_input` 中处理自定义命中并调用 `accept_event()`。正文推进优先走 `_unhandled_input`。若旧项目在 `_input` 或轮询中提前翻页，单独拦截控件可能来不及。[事件顺序](https://docs.godotengine.org/en/stable/tutorials/inputs/inputevent.html) · [Control](https://docs.godotengine.org/en/stable/classes/class_control.html)
- 将 PC、屏内按钮与系统返回归一到动作路由。区分按下和抬起，检查触摸模拟鼠标是否造成重复提交。滑动跨过快读按钮时取消本次点击。工具栏动画未完成时，命中规则必须明确。
- 在 Android 上将 [DisplayServer 的安全区数据](https://docs.godotengine.org/en/stable/classes/class_displayserver.html)换算到当前窗口与 Viewport。屏幕方向变化时更新布局。系统返回的宿主退出策略需与自定义导航协调。

## 资源与构建

- 已导入的资源可用 `ResourceLoader.load_threaded_request`，查询完成状态后再取结果。提前 `load_threaded_get` 可能阻塞。媒体卷自定义字节流另记文件读取、解码和纹理创建。后台任务只交付数据，在主线程更新活动场景树。[后台加载](https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html) · [线程安全](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html)
- 需要网络分发时，建立有并发上限的请求队列。每个活跃请求使用独立的 [HTTPRequest](https://docs.godotengine.org/en/stable/classes/class_httprequest.html) 实例，`use_threads` 与并发数分别配置。取消时清理未完成的临时文件，确认版本、长度和校验结果后才切换资源索引。先测单请求，再测小规模并发。
- 在授权构建时按[目标版本的 Android 导出流程](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html)核对模板、ABI、包名、版本、文件过滤规则和只读资源路径。先检查可读性与离线启动。签名材料独立保管。

### 导出后抽查最终成品

先按相对路径、长度、哈希和编码记录源文件与派生文件的关系。估算签名、对齐和目录开销。合并大资源时，按实际读取器分别读取卷首、卷尾、跨边界条目和大偏移处的媒体。对无损项目校验还原字节，对有损项目核对透明度、分辨率、色差和实际画面。再把最终安装包的哈希对应到签名、冷启、旧档和设备实测。版本号相同的多次构建要分开记录。见[大资源包实例](limelight.md)和[手机构建核对](sanoba.md)。

## 首轮定位

快读后闪出上一章图片，先查旧任务完成时的世代号。菜单遮住正文仍能翻页，按时间记录最早消费输入的节点。性能只在真机下降，先按相同场景拆开资源等待、提交和实际帧间隔。完成一项后复跑分支与跨进程读档。
