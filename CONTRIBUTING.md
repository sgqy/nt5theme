# Contributing

## Development

You need Node.js 24 or later.

| Command | Result |
| --- | --- |
| `npm ci` | Installs the tools. |
| `npm test` | Checks the types and runs the tests. |
| `npm run preview` | Starts the installed VS Code with a separate profile and saves screenshots in `build/preview`. |
| `npm run preview -- --flat` | Does the same with flat pane edges. |
| `npm run package` | Makes the file `vscode-nt5theme-<version>.vsix`. |

Make the package on Windows (x64). The package contains the Koffi module of the computer that makes it. The square window corners need the module for Windows (x64).

To try a package, run the command **Extensions: Install from VSIX** in VS Code and select the file.

To change an icon, read [assets/README.md](assets/README.md).

## Releases

1. Change `version` in `package.json` and `package-lock.json`. Add a section to `CHANGELOG.md`.
2. Commit the change and push it to `main`.
3. Push a tag `vX.Y.Z` that matches the version.

The Release workflow then runs the tests, makes the VSIX file and attaches it to a GitHub release.

The job that publishes to the Visual Studio Marketplace is off. To start it, do these steps:

1. Add a Trusted Publishing policy to the publisher `sgqy`. Use the repository `sgqy/vscode-nt5theme`, the workflow `release.yml` and no environment.
2. Set the repository variable `PUBLISH_TO_MARKETPLACE` to `true`.

If you rename the repository or `release.yml`, change the policy too.
