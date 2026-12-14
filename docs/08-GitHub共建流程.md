# 08 · GitHub 共建流程（超详细网页端版）

> 目标：让完全没用过 GitHub 的人，也能把代码/文档贡献到 OKWW-GB，并让
> [Contributors](https://github.com/Moore-king/OKWW-GB) 页面留下你的头像。
> 全程不需要命令行。

## 0. 为什么 GitHub 是唯一通道

合并进 OKWW-GB = 你的提交进入主仓库的历史。**只有走 GitHub 的 Pull Request，
你的提交作者信息才会出现在 Contributors 页面**。把文件发群里让维护者手工放进去，
历史里就没有你（这不是我们想要的）。

## 1. 注册与准备


1. [github.com/signup](https://github.com/signup) 注册（用户名建议用你群里的昵称，
   方便对上号）；
2. 没有任何其他设置需要改，网页端操作全程可用。

## 2. 路线 A：改现有文件/加文档（最简单，纯网页）

以"给 OKWW-GB 的 README 提个改进"为例。

> ℹ️ **关于本节截图**：全部实拍自**原版仓库 ok-oldking/ok-wuthering-waves**——
> 因为 Fork 流程只在"你没有写权限的仓库"出现，维护者自己的仓库看不到，所以用
> 原版仓库演示最真实。**你实际操作时，把地址里的仓库换成 `Moore-king/OKWW-GB`
> 即可**——页面元素、按钮位置完全一致，只有仓库名和 README 内容不同。
> （这也解释了截图里的 README 为什么和 OKWW-GB 的不一样：那是上游的。）

1. 打开要贡献的仓库的 README 文件页（截图以
   [ok-oldking/ok-wuthering-waves](https://github.com/ok-oldking/ok-wuthering-waves)
   为例；给 OKWW-GB 提贡献就打开
   [github.com/Moore-king/OKWW-GB](https://github.com/Moore-king/OKWW-GB)）；
2. 点文件右上角**铅笔图标**（Edit）：

   ![文件右上角的铅笔编辑图标（实拍）](images/pencil-icon.png)

3. **没有写权限的账号**（群友的正常情况）：点铅笔后 GitHub 提示
   **"You need to fork this repository to propose changes."**——点绿色
   **Fork this repository** 按钮，复制一份到你账号下（fork 的存在就是共建的一部分）：

   ![Fork this repository 提示（实拍）](images/fork-prompt.png)

4. fork 后自动进入网页编辑器，**改内容 → 顶部可点 Preview 预览**。注意提交按钮
   在**右上角**（不在底部）：

   ![编辑器与右上角 Commit changes（实拍）](images/editor-commit-changes.png)

5. 点右上角绿色 **Commit changes...** → 弹出的提交框里写一句说明（改了什么）→
   点框里的 **Propose changes**；
   ![提交弹窗与 Propose changes（实拍）](images/commit-dialog.png)
6. 跳到 PR 创建页：写标题与说明（改了什么、为什么）→ **Create pull request**；
   ![Comparing changes 与 Create pull request（实拍）](images/pr-create.png)
7. 维护者会在 PR 页面回复/审核；
8. **PR 被合并后，你的头像自动出现在 Contributors 页面**，README 致谢也会加上你。

> ⚠️ **维护者与群友看到的界面不一样**：
> - **群友（无写权限）**：点铅笔 → Fork 提示 → 改 → 右上角 Commit changes... →
>   弹窗 Propose changes → Create pull request（官方自动 fork 流程）；
> - **维护者本人（有写权限，编辑自己的仓库）**：没有 Fork 提示，直接
>   **Commit changes** 提交即可，不需要 PR。
>
> 流程依据 docs.github.com《Editing files》《Creating a pull request from a fork》，
> 并经维护者以无写权限账号在 ok-oldking/ok-wuthering-waves 实测校准（2026-12-14）。

## 3. 路线 B：添加新文件/新插件（网页端也可以）

1. 在自己 fork 的仓库里（`github.com/<你的用户名>/OKWW-GB`），进入目标目录
   （如 `ok-ww/data/apps/ok-ww/working/ok_import/`）；
2. **Add file → Upload files**，把你的插件文件夹内容拖进去；
   > 注意路径结构要和发行包一致：`ok_import/<插件名>/manifest.json` 等；
3. Commit → 推送后 fork 首页出现黄色横幅，点 **Compare & pull request**（或者
   **Contribute → Open pull request**，两种入口等价）→ 确认 base 是
   `Moore-king/OKWW-GB` 的 `master` → 写描述 → **Create pull request**；
   > 注：fork 刚建立、还没有领先提交时，首页不会出现黄色横幅——此时直接用
   > 编辑器流程（路线 A 同款）或 Contribute 菜单即可，横幅只在有领先提交后出现。
4. 描述里写：插件是什么、怎么用、测试过什么。

## 4. 路线 C：命令行（进阶，适合持续开发插件）

```bash
# 1. 克隆你 fork 的仓库
git clone https://github.com/<你的用户名>/OKWW-GB.git
cd OKWW-GB

# 2. 建分支（每个功能/插件一个分支，好管理）
git checkout -b add-my-plugin

# 3. 把插件放进来（或直接在这里开发）
#    ok-ww/data/apps/ok-ww/working/ok_import/ok_my_plugin/...

# 4. 提交——【重要】git 会记录你的作者信息，这就是 Contributors 的来源
git add .
git commit -m "feat: 新增 ok_my_plugin 插件"

# 5. 推到你自己的 fork，然后网页上创建 PR
git push origin add-my-plugin
```

> 第一次 push 会弹出 GitHub 登录（浏览器授权），照提示走即可。
> 如果想更省事，装 [GitHub Desktop](https://desktop.github.com/) 图形客户端。

## 5. 报 bug / 提建议（不用写代码也能贡献）

1. [Issues 页面](https://github.com/Moore-king/OKWW-GB/issues) → **New issue**；
2. 按模板写：**什么版本、做了什么操作、期望什么、实际什么、贴日志**
   （日志在 `ok-ww\data\apps\ok-ww\working\logs\ok-script.log`，用代码块贴）；
3. 确认 bug 的群友 = 文档贡献者，同样会进致谢名单。

1. [Issues 页面](https://github.com/Moore-king/OKWW-GB/issues) → 右上角绿色
   **New issue**：

   ![Issues 列表（上游 ok-oldking 实拍）](images/issues-list.png)

2. 点绿色 **New issue** → 有模板的仓库会先弹出模板选择（上游 ok-oldking 实拍，
   OKWW-GB 也已提供同款 BUG 反馈 / 新功能建议 / 使用咨询模板）：

   ![带模板的 New issue（上游实拍）](images/issue-templates-upstream.png)

3. 选一个模板 → 填 **Title** 与描述：什么版本、做了什么操作、期望什么、实际什么、
   贴日志（日志在 `working\logs\ok-script.log`，用代码块贴）→ 点绿色 **Create**。

3. 确认 bug 的群友 = 文档贡献者，同样会进致谢名单。

## 6. PR 之后发生什么

| 维护者动作 | 你的状态 |
|---|---|
| 提出 review 意见 | PR 页面会收到评论，按意见改（路线 A/B 直接在网页改，路线 C 改完再 push，PR 自动更新） |
| 测试你的插件 | 审核期，耐心等 |
| **Merge**（合并） | 🎉 你的提交进入主仓库历史，Contributors 页面出现你的头像 |
| 下一个发行包 | 你的插件/文档随软件内更新到达所有用户 |

## 7. 让署名完整的小细节

1. **git 用户名/邮箱**：命令行用户在 `git config` 里填你 GitHub 的用户名和邮箱
   （GitHub noreply 邮箱最稳妥：`<数字>+<用户名>@users.noreply.github.com`，
   在 GitHub Settings → Emails 里能看到）；
2. **网页端提交**自动带你的账号，无需配置；
3. 合并方式：维护者用 **merge commit / rebase**（不是 squash）保留你的作者信息——
   这是维护者的责任，见 09 章。
