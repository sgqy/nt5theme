# NT5 Classic

NT5 Classic gives VS Code the Windows Classic look of Windows 2000 and Windows XP.

![VS Code with NT5 Classic](media/screenshot.png)

## Features

- **Color theme**: the Windows Standard colors. The code colors are similar to the colors of old Visual Studio versions. The terminal has the 16 console colors.
- **Product icons**: 241 pixel-art pictures for the toolbars, the side bars and the title bar.
- **File icons**: 79 pixel-art pictures for files and folders.
- **Classic layout**: raised bars between the panes, a menu bar, and scroll bars with arrow buttons.
- **Square window corners** on Windows 11.

## Install

You need VS Code 1.149 or later, and Node.js 24 or later to build the package.

1. Get a copy of this repository.
2. Run `npm ci`.
3. Run `npm run package`. This makes the file `nt5theme-<version>.vsix`. The square window corners work only if you make the package on Windows (x64).
4. In VS Code, run the command **Extensions: Install from VSIX** and select the file.

## Use

1. Run the command **Preferences: Color Theme** and select **NT5 Classic**.
2. A message asks if you also want the classic layout. Select **Apply**.
3. Restart VS Code.

The extension has two commands:

| Command | Result |
| --- | --- |
| **NT5 Classic: Apply the Classic Look** | Selects the three themes and changes your user settings to the classic layout. |
| **NT5 Classic: Restore the Previous Look** | Puts your old settings back. If you changed a setting after **Apply**, that setting keeps your value. |

The file [src/classic-settings.ts](src/classic-settings.ts) shows all settings that **Apply** changes.

Run **Restore the Previous Look** before you remove the extension.

## Settings

### `nt5theme.paneEdges`

This setting selects the edges between the panes. It has an effect only after you apply the classic look.

- `raised` (default): raised bars with a light edge and a dark edge. Tabs and list rows have round corners, because the bars need the modern layout of VS Code.
- `flat`: one line between the panes. Tabs and list rows have square corners.

### `nt5theme.windowCorners`

This setting selects the corners of the VS Code windows. It has an effect only on Windows 11 (x64), while the color theme is active.

- `square` (default): square corners.
- `system`: the normal corners of Windows.

### `editor.scrollbar.*`

The editor has three options for arrow buttons, but VS Code does not show them in its settings. This extension adds them to the list:

- `editor.scrollbar.verticalHasArrows`
- `editor.scrollbar.horizontalHasArrows`
- `editor.scrollbar.arrowSize`

## Limits

This extension uses only public VS Code functions and public Windows functions. It does not change the program files of VS Code. For this reason, some parts are not the same as in Windows Classic:

- Buttons, text boxes, menus and dialogs have round corners and flat borders.
- The title bar has one color. It has no gradient.
- Each pane has one border color. Only the bar next to the left side bar has a correct light edge and dark edge.
- Lists and the terminal have no arrow buttons on their scroll bars.
- The text of the user interface keeps its font.

VS Code uses NT5 Classic as a high contrast theme. Some extensions then show their high contrast colors.

File icons are sharp at a screen scale of 100%, 150% and 200%. At 125%, some icons are a little soft.

## Development

| Command | Result |
| --- | --- |
| `npm ci` | Installs the tools. |
| `npm test` | Checks the types and runs the tests. |
| `npm run preview` | Starts the installed VS Code with a separate profile and saves screenshots in `build/preview`. |
| `npm run package` | Makes the VSIX file. |

To change an icon, read [assets/README.md](assets/README.md).

### Releases

1. Change `version` in `package.json` and `package-lock.json`. Add a section to `CHANGELOG.md`.
2. Commit the change and push it to `main`.
3. Push a tag `vX.Y.Z` that matches the version.

The Release workflow then runs the tests, makes the VSIX file and attaches it to a GitHub release.

The extension is not on the Visual Studio Marketplace yet. The job that publishes it there is off. To start it, do these steps:

1. Add a Trusted Publishing policy to the publisher `sgqy`. Use the repository `sgqy/nt5theme`, the workflow `release.yml` and no environment.
2. Set the repository variable `PUBLISH_TO_MARKETPLACE` to `true`.

## License

NT5 Classic has the [MIT license](LICENSE). All icons are original drawings. The file [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt) contains the licenses of other code in the VSIX file.

Microsoft did not make this extension and does not support it. Windows and Visual Studio are trademarks of Microsoft.
