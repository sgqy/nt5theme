import * as vscode from 'vscode';
import { CLASSIC_SETTINGS, PANE_EDGES, THEME_SETTINGS } from './classic-settings.ts';
import {
  type Backup,
  planRestore,
  planSettings,
  type UserSettings,
  writeSettings,
} from './settings-switch.ts';
import { loadWindowCorners, type SetCorners } from './window-corners.ts';

const BACKUP_KEY = 'settingsBackup';
const OFFERED_KEY = 'classicLookOffered';
const CORNERS_SETTING = 'nt5theme.windowCorners';
const EDGES_SETTING = 'nt5theme.paneEdges';

/** A new floating window is not ready when the event for its editor group arrives. */
const NEW_WINDOW_DELAY_MS = 500;

const userSettings: UserSettings = {
  read: (key) => vscode.workspace.getConfiguration().inspect(key)?.globalValue,
  write: (key, value) =>
    vscode.workspace.getConfiguration().update(key, value, vscode.ConfigurationTarget.Global),
};

export function activate(context: vscode.ExtensionContext): void {
  context.subscriptions.push(
    vscode.commands.registerCommand('nt5theme.applyClassicLook', () => applyClassicLook(context)),
    vscode.commands.registerCommand('nt5theme.restorePreviousLook', () =>
      restorePreviousLook(context),
    ),
    vscode.window.onDidChangeActiveColorTheme(() => offerClassicLook(context)),
    vscode.workspace.onDidChangeConfiguration((event) => {
      if (event.affectsConfiguration(EDGES_SETTING)) {
        void updatePaneEdges(context);
      }
    }),
  );
  keepWindowCorners(context);
  void offerClassicLook(context);
}

/** Whether the color theme of this extension is the one that VS Code shows now. */
function isThemeActive(): boolean {
  if (vscode.window.activeColorTheme.kind !== vscode.ColorThemeKind.HighContrastLight) {
    return false;
  }
  // VS Code tells only the kind of the active theme, so its name must come from the settings.
  const settings = vscode.workspace.getConfiguration();
  const names = settings.get('window.autoDetectColorScheme')
    ? ['workbench.preferredLightColorTheme', 'workbench.preferredDarkColorTheme']
    : ['workbench.colorTheme'];
  if (settings.get('window.autoDetectHighContrast')) {
    names.push('workbench.preferredHighContrastLightColorTheme');
  }
  return names.some((name) => settings.get(name) === THEME_SETTINGS['workbench.colorTheme']);
}

// ---- The settings ----
function paneEdges(): Readonly<Record<string, unknown>> {
  const value = vscode.workspace.getConfiguration().get(EDGES_SETTING);
  return value === 'flat' ? PANE_EDGES.flat : PANE_EDGES.raised;
}

function planClassicLook(context: vscode.ExtensionContext) {
  return planSettings(
    userSettings,
    { ...THEME_SETTINGS, ...CLASSIC_SETTINGS, ...paneEdges() },
    context.globalState.get<Backup>(BACKUP_KEY, {}),
  );
}

async function applyClassicLook(context: vscode.ExtensionContext): Promise<void> {
  const { changes, backup } = planClassicLook(context);
  // The command itself shows that the user knows about the classic look.
  await context.globalState.update(OFFERED_KEY, true);
  // Save the old values first, so that they are safe if VS Code closes during the changes.
  await context.globalState.update(BACKUP_KEY, backup);
  const refused = await writeSettings(userSettings, changes);
  const note = refused.length > 0 ? ` VS Code did not accept: ${refused.join(', ')}.` : '';
  const undo = 'Undo';
  const answer = await vscode.window.showInformationMessage(
    `The classic look is on. Restart VS Code to see the new title bar and menus.${note}`,
    undo,
  );
  if (answer === undo) {
    await restorePreviousLook(context);
  }
}

/** Change the layout at once, but only for a user who has the classic look. */
async function updatePaneEdges(context: vscode.ExtensionContext): Promise<void> {
  const earlier = context.globalState.get<Backup>(BACKUP_KEY);
  // Each window gets the event, but only one of them must write the settings.
  if (!earlier || !vscode.window.state.focused) {
    return;
  }
  const { changes, backup } = planSettings(userSettings, paneEdges(), earlier);
  await context.globalState.update(BACKUP_KEY, backup);
  const refused = await writeSettings(userSettings, changes);
  if (refused.length > 0) {
    void vscode.window.showWarningMessage(`VS Code did not accept: ${refused.join(', ')}.`);
  }
}

async function restorePreviousLook(context: vscode.ExtensionContext): Promise<void> {
  const backup = context.globalState.get<Backup>(BACKUP_KEY);
  if (!backup) {
    void vscode.window.showInformationMessage('There are no earlier settings to restore.');
    return;
  }
  const refused = await writeSettings(userSettings, planRestore(userSettings, backup));
  // Keep the values that could not be restored, so that the user can try again.
  const rest = Object.fromEntries(refused.map((key) => [key, backup[key]]));
  await context.globalState.update(BACKUP_KEY, refused.length > 0 ? rest : undefined);
  void vscode.window.showInformationMessage(
    refused.length > 0
      ? `VS Code did not accept the earlier value of: ${refused.join(', ')}.`
      : 'Your earlier settings are back. Restart VS Code to see the earlier title bar and menus.',
  );
}

/** Offer the settings once, when the user selects the color theme for the first time. */
async function offerClassicLook(context: vscode.ExtensionContext): Promise<void> {
  if (!isThemeActive() || context.globalState.get(OFFERED_KEY)) {
    return;
  }
  const { changes } = planClassicLook(context);
  if (changes.length === 0) {
    return;
  }
  await context.globalState.update(OFFERED_KEY, true);
  const apply = 'Apply';
  const answer = await vscode.window.showInformationMessage(
    `Do you also want the classic icons, pane edges, menu bar and scroll bars? This changes ${changes.length} user settings. "NT5 Classic: Restore the Previous Look" puts them back.`,
    apply,
    'No',
  );
  if (answer === apply) {
    await applyClassicLook(context);
  }
}

// ---- The window corners ----
function keepWindowCorners(context: vscode.ExtensionContext): void {
  let corners: Promise<SetCorners | undefined> | undefined;
  let square = false;
  const update = async (): Promise<void> => {
    const wanted =
      isThemeActive() && vscode.workspace.getConfiguration().get(CORNERS_SETTING) === 'square';
    // Do nothing at all for a user of another theme.
    if (!wanted && !square) {
      return;
    }
    square = wanted;
    corners ??= loadWindowCorners();
    try {
      (await corners)?.(square);
    } catch (error) {
      console.error('NT5 Classic cannot change the window corners.', error);
    }
  };

  let timer: NodeJS.Timeout | undefined;
  context.subscriptions.push(
    vscode.window.onDidChangeActiveColorTheme(update),
    vscode.window.onDidChangeWindowState(update),
    vscode.window.tabGroups.onDidChangeTabGroups(({ opened }) => {
      if (opened.length > 0) {
        clearTimeout(timer);
        timer = setTimeout(update, NEW_WINDOW_DELAY_MS);
      }
    }),
    vscode.workspace.onDidChangeConfiguration((event) => {
      if (event.affectsConfiguration(CORNERS_SETTING)) {
        void update();
      }
    }),
    { dispose: () => clearTimeout(timer) },
  );
  void update();
}
