# Adneuron for ChatGPT

The ChatGPT app package for [Adneuron](https://adneuron.ai): Google, Meta, LinkedIn, Amazon,
TikTok and Pinterest ads in ChatGPT. The package connects ChatGPT to Adneuron's hosted MCP
server (`https://mcp.adneuron.ai/mcp`); ChatGPT handles sign-in. It holds no credentials and
no server code.

## What's in it

| Path | What it is |
|---|---|
| `plugin.json` | The listing: name, descriptions, starter prompts, logo, links and reviewer test cases |
| `mcp.json` | The Adneuron MCP server address |
| `assets/logo.png` | The app logo (512×512) |
| `skills/` | Workflows ChatGPT follows for campaigns, reporting and optimization on each platform |
| `references/tool-stage-map.json` | Every Adneuron tool and the workflow step it fits (informational; the live server decides) |

## Build the ZIP

```sh
DEMO_RECORDING_URL='<link to the demo video>' ./scripts/build-zip.sh
```

This writes `dist/adneuron-chatgpt-<version>.zip` from the committed files only. Upload it in
OpenAI's dashboard as a new version of the existing Adneuron app. The demo video link is kept
out of this repo; the script stops if `DEMO_RECORDING_URL` is not set, because OpenAI's review
needs it.

## Releasing a new version

1. **Refresh the tool list** if the Adneuron server's tools changed: export its published tool
   list to a JSON file and run `scripts/update-tool-map.py <file>`. It reports the tools added and
   removed. Update any skill or test case that names a removed tool, and check the stages it gave
   new tools.
2. **Edit the package** on a branch: listing text, skills, logo or test cases. Each reviewer test
   case must use tools that work in the sample review workspace and describe what they return.
3. **Raise `version`** in `plugin.json` (OpenAI needs a higher version for every upload) and write
   `release_notes` saying what changed.
4. **Check it:** `python3 scripts/check-package.py`. It confirms the files parse, the listing text
   fits OpenAI's limits, the logo is a square PNG, every tool named is in the tool list, and no
   demo or Drive link is committed. The same check runs on every pull request.
5. **Review and merge** the pull request.
6. **Build** from `main` with the demo link (kept in the owner's records, never committed):
   `DEMO_RECORDING_URL='<link>' ./scripts/build-zip.sh`.
7. **Upload** `dist/adneuron-chatgpt-<version>.zip` in OpenAI's dashboard as a new version of the
   existing Adneuron app, not a new app. Add a short note for the review team saying what changed.
8. **After approval,** rescan the app in OpenAI's dashboard and confirm there are no findings.

## License

The code and text are under the MIT License (see `LICENSE`). The Adneuron name and logo belong
to Adneuron LLC and are not covered by that license.

## Support

support@adneuron.ai · [Privacy](https://adneuron.ai/privacy) · [Terms](https://adneuron.ai/terms)
