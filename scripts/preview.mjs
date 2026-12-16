// Opens the installed VS Code with this extension in a separate profile, and takes screenshots.
//
//   npm run preview                 take the screenshots of all scenes into build/preview/
//   npm run preview -- menu search  take only these scenes
//   npm run preview -- --flat       use the flat edges of the panes (nt5theme.paneEdges)
//   npm run preview -- --open       leave the window open and take no screenshots
//   npm run preview -- --colors     write the value of every workbench color to build/colors.json
//
// The profile is in build/, so your own settings and extensions are not touched. The program is
// found through the CODE_EXE environment variable, then in the default install folder.
import { execFileSync, spawn } from 'node:child_process';
import { appendFileSync, cpSync, mkdirSync, rmSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { setTimeout as sleep } from 'node:timers/promises';
import { chromium } from 'playwright-core';
import { CLASSIC_SETTINGS, PANE_EDGES, THEME_SETTINGS } from '../src/classic-settings.ts';

const root = path.resolve(import.meta.dirname, '..');
const build = path.join(root, 'build');
const args = process.argv.slice(2);
const exe =
  process.env.CODE_EXE ??
  path.join(process.env.LOCALAPPDATA ?? '', 'Programs', 'Microsoft VS Code', 'Code.exe');
const PORT = 9378;
const edges = args.includes('--flat') ? 'flat' : 'raised';

const profile = path.join(build, 'profile');
const workspace = path.join(build, 'sample');
rmSync(profile, { recursive: true, force: true });
rmSync(workspace, { recursive: true, force: true });
mkdirSync(path.join(profile, 'User'), { recursive: true });
cpSync(path.join(root, 'scripts', 'sample'), workspace, { recursive: true });
// A repository of its own with one change, for the source control view.
const git = (...command) =>
  execFileSync('git', ['-c', 'user.name=sample', '-c', 'user.email=sample@localhost', ...command], {
    cwd: workspace,
    stdio: 'ignore',
  });
git('init', '-b', 'main');
git('add', '-A');
git('commit', '-m', 'Add the sample files');
appendFileSync(path.join(workspace, 'src', 'notepad.cpp'), '\n// The end of the file.\n');
writeFileSync(path.join(workspace, 'docs', 'new.txt'), 'A new file.\n');
writeFileSync(
  path.join(profile, 'User', 'settings.json'),
  JSON.stringify(
    {
      ...CLASSIC_SETTINGS,
      ...THEME_SETTINGS,
      ...PANE_EDGES[edges],
      'nt5theme.paneEdges': edges,
      'security.workspace.trust.enabled': false,
      'telemetry.telemetryLevel': 'off',
      'update.mode': 'none',
      'workbench.startupEditor': 'none',
      'extensions.ignoreRecommendations': true,
      'workbench.secondarySideBar.defaultVisibility': 'hidden',
    },
    null,
    2,
  ),
);

// Variables of a surrounding VS Code or Electron process would change how the program starts.
const env = Object.fromEntries(
  Object.entries(process.env).filter(([key]) => !/^(VSCODE_|ELECTRON_)/.test(key)),
);
const code = spawn(
  exe,
  [
    `--user-data-dir=${profile}`,
    `--extensions-dir=${path.join(build, 'extensions')}`,
    `--extensionDevelopmentPath=${root}`,
    '--skip-welcome',
    '--skip-release-notes',
    ...(args.includes('--open') ? [] : [`--remote-debugging-port=${PORT}`]),
    workspace,
    path.join(workspace, 'src', 'notepad.cpp'),
  ],
  { env, stdio: 'ignore', detached: args.includes('--open') },
);
if (args.includes('--open')) {
  code.unref();
  process.exit(0);
}

async function until(probe) {
  for (let i = 0; i < 120; i += 1) {
    const value = await Promise.resolve(probe()).catch(() => undefined);
    if (value) return value;
    await sleep(500);
  }
  throw new Error('VS Code did not become ready.');
}
const browser = await until(() => chromium.connectOverCDP(`http://127.0.0.1:${PORT}`));
const page = await until(() =>
  browser.contexts()[0]?.pages().find((p) => p.url().includes('workbench.html')),
);

const run = async (command) => {
  await page.keyboard.press('F1');
  await page.locator('.quick-input-widget input').first().fill(`>${command}`);
  await sleep(500);
  await page.keyboard.press('Enter');
  await sleep(900);
};

/** Each scene brings the window into one state. They run in this order in the same window. */
const scenes = {
  editor: async () => {
    await page.locator('.explorer-folders-view .monaco-list-row', { hasText: 'assets' }).first().click();
    await page.locator('.monaco-editor .view-line', { hasText: 'WinMain' }).first().click();
    await page.keyboard.press('Home');
    await page.keyboard.press('Shift+ArrowDown');
    await page.keyboard.press('Shift+ArrowDown');
  },
  menu: async () => {
    await page.locator('.menubar-menu-button').nth(0).click();
    await sleep(400);
    await page.keyboard.press('ArrowDown');
  },
  palette: async () => {
    await page.keyboard.press('Escape');
    await page.keyboard.press('Escape');
    await page.keyboard.press('F1');
    await page.locator('.quick-input-widget input').first().fill('>view');
  },
  find: async () => {
    await page.keyboard.press('Escape');
    await page.locator('.monaco-editor .view-line', { hasText: 'WinMain' }).first().click();
    await page.keyboard.press('Control+h');
  },
  search: async () => {
    await page.keyboard.press('Escape');
    await page.keyboard.press('Control+Shift+h');
    await page.locator('.search-widget textarea').first().fill('int');
    await page.keyboard.press('Enter');
  },
  scm: () => run('View: Show Source Control'),
  debug: () => run('View: Show Run and Debug'),
  extensions: () => run('View: Show Extensions'),
  terminal: async () => {
    await run('View: Show Explorer');
    await run('Terminal: Create New Terminal');
    await sleep(2500);
  },
  problems: () => run('Problems: Focus on Problems View'),
  settings: async () => {
    await run('View: Close Panel');
    await run('Preferences: Open Settings (UI)');
    await sleep(1500);
  },
  dialog: async () => {
    await page.keyboard.press('Escape');
    await sleep(500);
    await run('Help: About');
  },
};

try {
  await page.waitForSelector('.monaco-editor .view-line', { timeout: 60_000 });
  await sleep(4000);
  if (args.includes('--colors')) {
    const colors = await page.evaluate(() => {
      const element = document.querySelector('.monaco-workbench');
      const style = getComputedStyle(element);
      const names = new Set();
      for (const sheet of document.styleSheets)
        for (const rule of sheet.cssRules)
          if (rule.selectorText === '.monaco-workbench')
            for (const name of rule.style) if (name.startsWith('--vscode-')) names.add(name);
      return Object.fromEntries([...names].sort().map((n) => [n, style.getPropertyValue(n).trim()]));
    });
    writeFileSync(path.join(build, 'colors.json'), `${JSON.stringify(colors, null, 1)}\n`);
    console.log(`${Object.keys(colors).length} colors`);
  } else {
    const wanted = args.filter((arg) => !arg.startsWith('--'));
    const out = path.join(build, 'preview');
    mkdirSync(out, { recursive: true });
    const cdp = await page.context().newCDPSession(page);
    for (const [name, scene] of Object.entries(scenes)) {
      if (wanted.length > 0 && !wanted.includes(name)) continue;
      try {
        await scene();
        await sleep(900);
      } catch (error) {
        console.error(`${name}: ${error.message.split('\n')[0]}`);
      }
      const { data } = await cdp.send('Page.captureScreenshot', { format: 'png' });
      writeFileSync(path.join(out, `${name}.png`), Buffer.from(data, 'base64'));
      console.log(`build/preview/${name}.png`);
    }
  }
} finally {
  await browser.close().catch(() => {});
  code.kill();
}
process.exit(0);
