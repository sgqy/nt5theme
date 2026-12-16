import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { test } from 'node:test';
import { CLASSIC_SETTINGS, PANE_EDGES, THEME_SETTINGS } from '../src/classic-settings.ts';

const root = path.resolve(import.meta.dirname, '..');
const read = (file: string) => JSON.parse(readFileSync(path.join(root, file), 'utf8'));
const { contributes } = read('package.json');

test('the theme settings name the themes of this extension', () => {
  assert.equal(contributes.themes[0].id, THEME_SETTINGS['workbench.colorTheme']);
  assert.equal(contributes.iconThemes[0].id, THEME_SETTINGS['workbench.iconTheme']);
  assert.equal(contributes.productIconThemes[0].id, THEME_SETTINGS['workbench.productIconTheme']);
});

test('each kind of pane edges has a layout, and all layouts set the same settings', () => {
  const { enum: kinds } = contributes.configuration.properties['nt5theme.paneEdges'];
  assert.deepEqual(Object.keys(PANE_EDGES), kinds);
  // A setting that only one layout sets would stay when the user changes to the other one.
  assert.deepEqual(Object.keys(PANE_EDGES.raised), Object.keys(PANE_EDGES.flat));
});

test('the command does not write its own default values', () => {
  for (const [key, { default: value }] of Object.entries<{ default: unknown }>(
    contributes.configuration.properties,
  )) {
    assert.notDeepEqual(CLASSIC_SETTINGS[key], value, key);
  }
});

for (const { path: file } of [...contributes.iconThemes, ...contributes.productIconThemes]) {
  test(`${file} refers only to icons and fonts that exist`, () => {
    const theme = read(file);
    const fonts = new Set<string>();
    for (const font of theme.fonts) {
      fonts.add(font.id);
      assert.ok(existsSync(path.join(root, 'themes', font.src[0].path)), font.id);
    }
    for (const [name, icon] of Object.entries<{ fontId?: string }>(theme.iconDefinitions)) {
      assert.ok(icon.fontId === undefined || fonts.has(icon.fontId), name);
    }
    for (const key of ['fileExtensions', 'fileNames', 'languageIds']) {
      for (const [item, icon] of Object.entries<string>(theme[key] ?? {})) {
        assert.ok(icon in theme.iconDefinitions, `${key}: ${item}`);
      }
    }
  });
}
