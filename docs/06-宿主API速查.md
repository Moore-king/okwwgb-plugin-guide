# 06 · 宿主 API 速查

> 全部来自宿主框架源码（OKWW-GB v4.0.1.13 系，2026-12-26 复核），按"你想干什么"组织。
> 用之前 `import` 不确定就 try/except + 降级（见 03 章宿主版本差异）。

## 界面：建页签与控件

```python
from ok.ui.qt.widget.CustomTab import CustomTab

class MyTab(CustomTab):
    icon = Icon.APPLICATION          # 或 "ok_my_plugin/assets/icon.png"
    name = "页签名"
    add_after_default_tabs = False   # True 排到默认页签后

    # 建卡片（QGroupBox 风格，标题+内容）
    card = self.add_card("卡片标题", some_widget, stretch=0)
    # 直接加控件
    self.add_widget(QPushButton("按钮"))
```

## 反馈：toast / 信息条 / 弹窗

```python
from ok.ui.qt.kit.feedback import show_toast, show_info_bar

# toast（右下角，自动消失）
show_toast(self.window(), "保存成功", title="我的插件", tone="success", duration=4000)
# tone: neutral / success / danger
# action：toast 里带按钮（点击跳页面的用法见"跳转"）
show_toast(self.window(), "发现新版本", action=("去看看", lambda: ...))

# 信息条（窗口顶部横条）
show_info_bar(self.window(), "内容", title="标题", error=True)
```

## 日志

```python
from ok import Logger
self.logger = Logger.get_logger(self.__class__.__name__)
self.logger.info("正常信息")          # 写入 working\logs\ok-script.log
self.logger.warning("警告")
self.logger.error("错误", exc_info=True)
```

> **禁止 print**——print 不进日志文件，用户反馈问题时你什么都看不到。

## 跳转：把用户带到某个页签

```python
window = self.window()
about_tab = getattr(window, "about_tab", None)
window.switch_to(about_tab)          # 跳到「关于」页
```

## 信号（Qt）

```python
from PySide6.QtCore import Signal

class MyTab(CustomTab):
    data_changed = Signal(object)     # 自定义信号

# 跨线程回主线程必须用 Signal（不能 QTimer.singleShot 跨线程，不可靠）
self.data_changed.emit(payload)
self.data_changed.connect(self._on_changed)   # 连接在 __init__ 里做
```

## 配置：持久化你插件自己的设置

```python
import json, pathlib
CFG = pathlib.Path(__file__).resolve().parent / "my_settings.json"

def load():
    try:
        return json.loads(CFG.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}

def save(data):
    CFG.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
```

> 存在插件目录内 = 随插件走、软件内更新不碰；别写到宿主的 configs 根下
> （那是主程序的领地）。

## 插件扩展点：接管宿主任务（战斗提供者，v4.0.1.13+）

```python
from ok.core.plugins import register_combat_provider

# 插件模块加载时调用一次；namespace 必须等于插件 folder / file_name（manifest 的 file_name）
register_combat_provider({
    "namespace": "ok_my_plugin",
    "replaces": {
        # 宿主原生任务类名 -> (插件内模块, 类名)
        "AutoCombatTask": ("my_combat_tasks", "AutoCombatTask"),
        "FarmEchoTask": ("my_combat_tasks", "FarmEchoTask"),
    },
})
```

- 宿主把原生任务**原地换成**插件提供的类（任务名、顺序、`-t` 入口照旧，不会出现两套同名任务）；
  插件停用 / 卸载 / 加载失败时自动还原原生任务——插件不需要自己反注册；
- 宿主只认这个通用契约，**宿主代码不 import 任何插件**；旧宿主没有该函数时用
  `try: ... except ImportError:` 跳过（插件自己的页签仍可手动跑任务）；
- 同 namespace 重复注册按最后一次覆盖；实现见宿主 `ok/core/plugins.py`
  （`register_combat_provider` / `unregister_combat_provider` / `get_combat_providers`）。

## 插件任务页与配置项约定（v4.0.1.13+）

- **插件任务页不重复列同名分组页签**：`ImportedTaskTab` 里任务的 `group_name` 若就是插件显示名
  （`script_name`），筛选栏只留「全部 / 手动 / 触发任务」，不再多一个同名分组页签；分区高度按
  任务条数收紧，不再把 1~2 条任务拉伸填满整列。
- **隐藏某个配置项**：在任务类的 `config_type` 里给键标 `{"hidden": True}`，设置页就不渲染它，
  但键仍保留在 `default_config` 与配置里（适合只给旧配置迁移/兼容用的字段）：

  ```python
  self.config_type["Legacy Option"] = {"hidden": True}   # 只隐藏，不删键
  ```

- **插件启停开关**：宿主把开关状态存在 `configs/plugin_switches.json`（`ok.core.plugins` 的
  `plugin_enabled` / `set_plugin_enabled`）；停用的插件重启后不会加载其任务/页签，重新启用即可恢复。

## 宿主主窗口与「关于」页

```python
window = self.window()                       # 顶层主窗口
about_tab = getattr(window, "about_tab", None)   # 关于页签对象
window.switch_to(about_tab)                  # 跳转
```

## 宿主版本差异的探测写法

```python
try:
    from ok.ui.qt.kit.feedback import show_toast
except ImportError:
    show_toast = None

if show_toast:
    show_toast(...)
else:
    self.logger.info("当前宿主版本不支持 toast，降级为日志")
```

## 国际化（可选）

```python
def tr(self, message):                        # CustomTab 已提供 tr()
    return translate_ui(message)              # 宿主目录 + 插件可自带词条
```

> 队伍工坊的 `translate_ui()` 带兜底词条表实现可直接参考——注意：如果你的文案
> 不进宿主词条表，`tr()` 会原样返回英文 key，直接写中文更省事。

## 图标

```python
from ok.core.icons import Icon
icon = Icon.APPLICATION                       # 内置图标
icon = "ok_my_plugin/assets/icon.png"         # 相对 ok_import 的路径
```
