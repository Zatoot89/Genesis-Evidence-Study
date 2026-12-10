# Using the Genesis Engine skill

The repository includes a publication copy of the existing [Genesis Engine skill](../skills/genesis-engine/SKILL.md), its agent metadata, scripts, reference evidence, and offline assets. Account-specific source links were replaced with archive names. The installation in the original workspace is separate.

- Read the [evidence ledger](../skills/genesis-engine/references/experience.md) to choose an appropriate route and inspect its observed limitations.
- Open the [model viewer](../skills/genesis-engine/assets/model/index.html) and [runner](../skills/genesis-engine/assets/runner/index.html) from a local checkout to exercise the bundled examples. The adjacent files supply the runtime and the embedded model data.
- Run the runner logic tests from the repository root with Node.js. These are the same lane, collision, restart and completion checks included with the skill.

```sh
node skills/genesis-engine/assets/runner/test.cjs
```

For runtime integration, follow the [SDK reference](../skills/genesis-engine/references/sdk-rc37.md) and select the actual release independently. The Leonardo Q40 and EduGenesis V12.1 routes depend on those external source packages. The hardware browser tests additionally require Qt WebEngine, and the stance analysis requires NumPy and SciPy.

## Additional historical routes

[Recovered engineering route map](../skills/genesis-engine/references/recovered-engineering.md) integrates the new recovered research. External dependencies and unavailable full native assets are listed in [archive status](archive-status.md).
