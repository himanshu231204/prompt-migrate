# Example: one prompt, one migration history

One assistant, one JSON config in `drafts/`. `run.py` takes it through the core lifecycle in a fresh project:

1. `init`, then replace the starter draft with `assistant.json`: a new system message and `temperature` 0.2
   instead of the starter's 0, so `diff` shows a visible change.
2. `diff` → `revision` → `upgrade --env dev` → `check`: the prompt is created in one revision.
3. `get assistant` reads the applied config back from `dev`.
4. `downgrade` → `current`: dev is back at base, and the prompt is gone with it.

```bash
python -m pip install -e .                    # from the repository root
python examples/single-prompt/run.py          # uses a temporary project, removed afterwards
python examples/single-prompt/run.py ./demo-project   # or keep the project to inspect it
```

The script runs the real CLI (`python -m promptmigrate`) and prints every command with its output. It stops with
that command's exit code if one fails. It never writes inside this folder. `PROJECT_DIR` must not exist yet:
`run.py` refuses an existing directory so a rerun never mixes an old project's state into the walkthrough.

Things to notice:

- `get` reads the applied config from local SQLite state, not the draft: after `downgrade` it is gone even though
  `drafts/assistant.json` is still there.
- `dev` is local SQLite state under `.promptmigrate/states/`. Nothing is deployed anywhere.
- `downgrade` reverts configuration only. It cannot undo anything an agent already did with the old configuration.
- `model` is the placeholder `provider/model-id`; PromptMigrate never calls a model.

`tests/contract/test_examples.py` runs this script on every test run.
