# NT5 Classic

English | [简体中文](README.zh-CN.md)

NT5 Classic gives VS Code the Windows Classic look of Windows 2000 and XP: the gray face, the navy title bar, pixel-art icons and square corners.

![VS Code with NT5 Classic](media/screenshot.png)

## Features

- **Color theme** with the Windows Standard colors. The syntax colors follow Visual Studio 6 to 2005, and the terminal has the 16 colors of the console.
- **Product icons**: 241 pictures for the activity bar, the toolbars, the debugger, the symbols and the title bar buttons. Arrows and check marks keep the color of the text.
- **File icons**: 79 pictures for files and folders.
- **Classic layout**: raised bars between the panes, a menu bar in the title bar, and scroll bars with arrow buttons.
- **Square window corners** on Windows 11.

The fonts hold a separate picture for each icon size, so the file icons are sharp at a screen scale of 100, 150 and 200 percent. At 125 percent, VS Code puts some icons between two pixels, and their left and right edges are a little soft. The arrow buttons of the scroll bars are fully sharp only at 100 percent.

## Usage

Requires VS Code 1.149 or later.

1. Build the extension with `npm ci` and `npm run package`, then install the file `nt5theme-*.vsix` with **Extensions: Install from VSIX**.
2. Select **NT5 Classic** with **Preferences: Color Theme**.
3. The extension offers to apply the classic layout. Select **Apply**, then restart VS Code.

| Command | Effect |
| --- | --- |
| **NT5 Classic: Apply the Classic Look** | Selects the three themes and writes the user settings of the classic layout. |
| **NT5 Classic: Restore the Previous Look** | Puts back the settings from before. A setting that you changed in the meantime keeps your value. |

Before you remove the extension, use **Restore the Previous Look**. The complete list of settings is in [src/classic-settings.ts](src/classic-settings.ts).

### Settings

- `nt5theme.paneEdges`: the edges of the side bars, the editor area and the panel. A change has an effect at once if the classic look is on.
  - `raised` (default): raised bars between the panes, with a light and a dark edge. This uses the modern layout of VS Code, which also gives round corners to tabs and to the rows of lists.
  - `flat`: one line between the panes. Tabs and the rows of lists have square corners.
- `nt5theme.windowCorners`: `square` (default) or `system`. It has an effect only on Windows 11 with an x64 processor, and only while the color theme is active. All windows of the same VS Code process get the same corners.
- `editor.scrollbar.verticalHasArrows`, `editor.scrollbar.horizontalHasArrows`, `editor.scrollbar.arrowSize`: the arrow buttons of the scroll bars. The editor reads these options, but VS Code does not list them. The extension declares them so that its command can write them.

## Limits

The extension uses the public extension API and public Windows functions. It does not change the files of VS Code. These parts of the classic look are not possible in this way:

- Buttons, text boxes, menus and dialogs keep their round corners of 4 to 8 pixels, and they have a flat border, not a raised one.
- Each pane has one border color for all four sides. The bar between the left side bar and the editor has a full bevel. Between the editor and the panel, both edges are dark. At a side bar on the right, the light and the dark edge are in the opposite order.
- The title bar has one color, not a gradient.
- Only the scroll bars of the editor have arrow buttons. The scroll bars of lists and of the terminal do not.
- The user interface keeps its font.

The theme is a high contrast theme for VS Code. Only such a theme can show selected text in white on navy. Because of this, some web views and extensions use their high contrast styles.

## Development

```sh
npm ci
npm test               # checks the types and runs the unit tests
npm run preview        # takes screenshots of the installed VS Code into build/preview
npm run preview -- --flat    # the same with flat pane edges
npm run package        # writes the VSIX file
```

[assets/README.md](assets/README.md) tells how to change the icons.

All icons are original drawings. NT5 Classic is not a product of Microsoft.
