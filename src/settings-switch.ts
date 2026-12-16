import { isDeepStrictEqual } from 'node:util';

/** Access to the user settings. `undefined` means that a setting is not in the settings file. */
export interface UserSettings {
  read(key: string): unknown;
  write(key: string, value: unknown): Thenable<void>;
}

/** For each changed setting: the value from before (missing if there was none), and the new one. */
export type Backup = Record<string, { before?: unknown; after: unknown }>;

/** A plain copy, because VS Code can return objects that are proxies. */
const plain = (value: unknown): unknown =>
  value === undefined ? undefined : JSON.parse(JSON.stringify(value));

/**
 * Find the settings that must change, and remember their values.
 *
 * If a value comes from an earlier call, the backup keeps the value from before that call.
 */
export function planSettings(
  settings: UserSettings,
  wanted: Readonly<Record<string, unknown>>,
  earlier: Backup,
): { changes: [key: string, value: unknown][]; backup: Backup } {
  const changes: [string, unknown][] = [];
  const backup: Backup = { ...earlier };
  for (const [key, after] of Object.entries(wanted)) {
    const current = plain(settings.read(key));
    if (isDeepStrictEqual(current, after)) {
      continue;
    }
    const known = earlier[key];
    const before = known && isDeepStrictEqual(current, known.after) ? known.before : current;
    backup[key] = before === undefined ? { after } : { before, after };
    changes.push([key, after]);
  }
  return { changes, backup };
}

/**
 * Put back the values of a backup. A setting that the user changed in the meantime keeps its
 * value. Returns the changes to make.
 */
export function planRestore(settings: UserSettings, backup: Backup): [key: string, value: unknown][] {
  return Object.entries(backup)
    .filter(([key, { after }]) => isDeepStrictEqual(plain(settings.read(key)), after))
    .map(([key, { before }]) => [key, before]);
}

/** Write the changes one after the other. Returns the settings that VS Code refused. */
export async function writeSettings(
  settings: UserSettings,
  changes: readonly (readonly [key: string, value: unknown])[],
): Promise<string[]> {
  const refused: string[] = [];
  for (const [key, value] of changes) {
    try {
      await settings.write(key, value);
    } catch {
      refused.push(key);
    }
  }
  return refused;
}
