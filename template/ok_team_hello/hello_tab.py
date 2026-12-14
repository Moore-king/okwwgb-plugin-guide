"""ok_team_hello —— OKWW-GB 插件最小模板。

用法：把整个 ok_team_hello 文件夹复制到发行包的
    ok-ww\\data\\apps\\ok-ww\\working\\ok_import\\
下，重命名文件夹与你自己的插件名（下划线），改 manifest.json 的
file_name/script_name 与本文件的类名、页签名，启动 OKWW-GB 即可。

详见 okwwgb-plugin-guide 手册 04/05 章。
"""
from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout

from ok import Logger
from ok.core.icons import Icon
from ok.ui.qt.widget.CustomTab import CustomTab


class HelloTab(CustomTab):
    """最小可用页签：一张卡片 + 一个按钮 + 日志 + toast。"""

    icon = Icon.APPLICATION          # 换成 "ok_team_hello/assets/icon.png" 用自己的图标
    name = "Hello 插件"              # 左侧页签名
    add_after_default_tabs = True    # 排到默认页签后面（队伍工坊同款）

    def __init__(self):
        super().__init__()
        self.logger = Logger.get_logger(self.__class__.__name__)

        # 布局：卡片里放内容（宿主的卡片自带边框与标题样式）
        self.add_card(
            "Hello, OKWW-GB",
            QLabel("这是你的第一个插件。把这段代码改成你的功能吧！\n\n"
                   "调试：改代码 → 完全退出 → 重新双击启动器。"),
        )

        # 一个按钮演示 toast 与日志
        btn = QPushButton("点我试试")
        btn.clicked.connect(self._on_click)
        self.add_widget(btn)

    def _on_click(self):
        self.logger.info("hello 按钮被点击")     # 日志进 working\\logs\\ok-script.log
        try:
            from ok.ui.qt.kit.feedback import show_toast
            show_toast(self.window(), "你好，插件世界！", title="Hello 插件",
                       tone="success", duration=4000)
        except ImportError:
            # 宿主版本差异降级：toast 不可用就写日志（03 章）
            self.logger.info("toast 不可用，降级为日志输出")
