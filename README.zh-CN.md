# NT5 Classic

[English](README.md) | 简体中文

NT5 Classic 把 VS Code 变成 Windows 2000 和 XP 的“Windows 经典”样式：灰色界面、藏蓝标题栏、像素图标和方角窗口。

![使用 NT5 Classic 的 VS Code](media/screenshot.png)

## 功能

- 颜色主题：采用“Windows 标准”配色。语法颜色参照 Visual Studio 6 到 2005，终端使用控制台的 16 色。
- 产品图标：241 幅图，用于活动栏、工具栏、调试器、符号和标题栏按钮。箭头和对勾跟随文字颜色。
- 文件图标：79 幅图，用于文件和文件夹。
- 经典布局：窗格之间有凸起的分隔条，菜单栏在标题栏里，滚动条带箭头按钮。
- 方角窗口：在 Windows 11 上生效。

图标字体为每种尺寸单独存了一幅图。屏幕缩放为 100%、150% 和 200% 时，文件图标是清晰的。缩放为 125% 时，VS Code 会把部分图标放在两个像素之间，图标的左右边缘略微发虚。滚动条的箭头按钮只在 100% 时完全清晰。

## 使用

需要 VS Code 1.149 或更高版本。

1. 运行 `npm ci` 和 `npm run package`，生成 `nt5theme-*.vsix`。用命令“扩展: 从 VSIX 安装”安装它。
2. 用命令“首选项: 颜色主题”选择 **NT5 Classic**。
3. 扩展会询问是否应用经典布局。点 **Apply**，然后重启 VS Code。

| 命令 | 作用 |
| --- | --- |
| **NT5 Classic: Apply the Classic Look** | 选中三个主题，并写入经典布局的用户设置。 |
| **NT5 Classic: Restore the Previous Look** | 恢复之前的设置。你后来改过的设置保持不变。 |

卸载扩展之前，先运行 **Restore the Previous Look**。全部设置见 [src/classic-settings.ts](src/classic-settings.ts)。

### 设置

- `nt5theme.paneEdges`：侧边栏、编辑器区域和面板的边缘。已应用经典布局时，修改后立即生效。
  - `raised`（默认）：窗格之间是凸起的分隔条，一侧亮，一侧暗。它使用 VS Code 的新布局，标签页和列表行会因此变成圆角。
  - `flat`：窗格之间只有一条线，标签页和列表行是直角。
- `nt5theme.windowCorners`：`square`（默认，方角）或 `system`（由系统决定）。它只在 Windows 11 的 x64 版本上生效，并且只在使用本颜色主题时生效。同一个 VS Code 进程的所有窗口使用同一种角。
- `editor.scrollbar.verticalHasArrows`、`editor.scrollbar.horizontalHasArrows` 和 `editor.scrollbar.arrowSize`：滚动条的箭头按钮。编辑器会读取这三个选项，但 VS Code 没有列出它们。本扩展声明了它们，这样命令才能写入。

## 限制

本扩展只用公开的扩展 API 和公开的 Windows 函数，不修改 VS Code 的文件。下面这些经典样式用这种方式做不到：

- 按钮、输入框、菜单和对话框保留 4 到 8 像素的圆角，边框是平的，没有凸起效果。
- 每个窗格的四条边只能用同一种颜色。左侧边栏与编辑器之间的分隔条有完整的明暗两边。编辑器与面板之间，两边都是暗色。侧边栏在右侧时，明暗顺序相反。
- 标题栏是单色，没有渐变。
- 只有编辑器的滚动条有箭头按钮。列表和终端的滚动条没有。
- 界面字体不变。

对 VS Code 来说，这是一个高对比度主题。只有这类主题能把选中的文字显示成藏蓝底白字。因此，部分 Webview 和扩展会使用它们的高对比度样式。

## 开发

```sh
npm ci
npm test               # 检查类型并运行单元测试
npm run preview        # 用已安装的 VS Code 截图，存到 build/preview
npm run preview -- --flat    # 同上，使用平的窗格边缘
npm run package        # 生成 VSIX 文件
```

修改图标的方法见 [assets/README.md](assets/README.md)。

所有图标都是自行绘制的。NT5 Classic 与微软无关。
