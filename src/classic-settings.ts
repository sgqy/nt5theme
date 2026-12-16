/**
 * The user settings that give the window its classic layout. A color theme cannot set them, so a
 * command writes them (extension.ts).
 */
export const CLASSIC_SETTINGS: Readonly<Record<string, unknown>> = {
  'workbench.shadows': false,

  // A caption with the title in it, and a full menu bar.
  'window.titleBarStyle': 'custom',
  'window.controlsStyle': 'custom',
  'window.customTitleBarVisibility': 'auto',
  'window.menuBarVisibility': 'classic',
  'window.menuStyle': 'custom',
  'window.dialogStyle': 'custom',
  'window.commandCenter': false,

  // Trees and scroll bars with the sizes of the common controls. The arrow buttons are options of
  // the editor that VS Code reads but does not list, so this extension declares them.
  'workbench.tree.indent': 16,
  'workbench.tree.renderIndentGuides': 'always',
  'workbench.list.smoothScrolling': false,
  'editor.scrollbar.vertical': 'visible',
  'editor.scrollbar.verticalScrollbarSize': 17,
  'editor.scrollbar.horizontalScrollbarSize': 17,
  'editor.scrollbar.verticalHasArrows': true,
  'editor.scrollbar.horizontalHasArrows': true,
  'editor.scrollbar.arrowSize': 17,
  'editor.roundedSelection': false,
  'editor.cursorBlinking': 'blink',
  'editor.cursorSmoothCaretAnimation': 'off',
  'editor.smoothScrolling': false,

  // The hint has links in a color that cannot be read on the black console.
  'terminal.integrated.initialHint': false,
};

/**
 * The settings for the edges of the panes, by the value of `nt5theme.paneEdges`.
 *
 * A bevel needs a light line next to a dark line. Only the modern layout has that: it shows each
 * pane as a card with its own border color and with gaps between the cards. But it also gives
 * round corners to the tabs and to the rows of lists, and no setting can change that. The earlier
 * layout has one line between two panes, and square tabs.
 */
export const PANE_EDGES = {
  raised: {
    'workbench.experimental.modernUI': true,
    'workbench.sizeCustomizations': { 'panels.cornerRadius': 0, 'panels.spacing': 2 },
  },
  flat: {
    'workbench.experimental.modernUI': false,
    'workbench.sizeCustomizations': { 'panels.cornerRadius': 0, 'panels.spacing': 0 },
  },
} as const;

/** The three themes of this extension, by the setting that selects each of them. */
export const THEME_SETTINGS = {
  'workbench.colorTheme': 'NT5 Classic',
  'workbench.iconTheme': 'nt5-classic-files',
  'workbench.productIconTheme': 'nt5-classic-icons',
} as const;
