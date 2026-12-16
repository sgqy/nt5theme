import assert from 'node:assert/strict';
import { test } from 'node:test';
import {
  planRestore,
  planSettings,
  type UserSettings,
  writeSettings,
} from '../src/settings-switch.ts';

/** A settings file in memory. `locked` lists the settings that it refuses to write. */
function memory(values: Record<string, unknown>, locked: string[] = []) {
  const settings: UserSettings = {
    read: (key) => values[key],
    write: async (key, value) => {
      if (locked.includes(key)) {
        throw new Error('not a registered setting');
      }
      if (value === undefined) {
        delete values[key];
      } else {
        values[key] = value;
      }
    },
  };
  return { values, settings };
}

const WANTED = { theme: 'classic', size: { radius: 0 }, smooth: false };

test('restore gives exactly the settings from before', async () => {
  const before = { theme: 'modern', size: { radius: 4 }, other: 1 };
  const { values, settings } = memory(structuredClone(before));
  const { changes, backup } = planSettings(settings, WANTED, {});
  await writeSettings(settings, changes);
  assert.deepEqual(values, { ...WANTED, other: 1 });
  // The backup goes through the storage of VS Code as JSON.
  await writeSettings(settings, planRestore(settings, JSON.parse(JSON.stringify(backup))));
  assert.deepEqual(values, before);
});

test('a setting that already has the value is not in the backup', () => {
  const { settings } = memory({ theme: 'classic' });
  const { changes, backup } = planSettings(settings, WANTED, {});
  assert.deepEqual(Object.keys(backup), ['size', 'smooth']);
  assert.equal(changes.length, 2);
});

test('a second call keeps the values from before the first call', async () => {
  const { values, settings } = memory({ theme: 'modern' });
  const first = planSettings(settings, WANTED, {});
  await writeSettings(settings, first.changes);
  const second = planSettings(settings, { ...WANTED, theme: 'classic 2' }, first.backup);
  await writeSettings(settings, second.changes);
  assert.equal(values.theme, 'classic 2');
  await writeSettings(settings, planRestore(settings, second.backup));
  assert.deepEqual(values, { theme: 'modern' });
});

test('restore does not touch a setting that the user changed later', async () => {
  const { values, settings } = memory({ theme: 'modern' });
  const { changes, backup } = planSettings(settings, WANTED, {});
  await writeSettings(settings, changes);
  values.theme = 'my own';
  await writeSettings(settings, planRestore(settings, backup));
  assert.deepEqual(values, { theme: 'my own' });
});

test('a refused setting is reported and does not stop the others', async () => {
  const { values, settings } = memory({}, ['size']);
  const { changes } = planSettings(settings, WANTED, {});
  assert.deepEqual(await writeSettings(settings, changes), ['size']);
  assert.deepEqual(values, { theme: 'classic', smooth: false });
});
