import { rmSync } from 'node:fs';
import { build, context } from 'esbuild';

const options = {
  entryPoints: ['src/extension.ts'],
  outfile: 'dist/extension.cjs',
  bundle: true,
  platform: 'node',
  format: 'cjs',
  // VS Code 1.149, the oldest supported version, runs extensions on Node.js 24.
  target: 'node24',
  external: ['vscode'],
  // The CommonJS version of Koffi loads its native modules with `require`, which esbuild can follow.
  // npm installs only the module for this computer, and the others stay out with no harm: the
  // extension loads Koffi only on Windows with an x64 processor.
  alias: { koffi: './node_modules/koffi/index.cjs' },
  loader: { '.node': 'copy' },
  assetNames: '[name]',
  sourcemap: process.argv.includes('--watch'),
  logLevel: 'info',
};

rmSync('dist', { recursive: true, force: true });
if (process.argv.includes('--watch')) {
  const session = await context(options);
  await session.watch();
} else {
  await build(options);
}
