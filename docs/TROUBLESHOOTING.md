# TROUBLESHOOTING — What a non-zero exit code means and how to recover

Find the exit code and the `Error: …` text in the table, run the command in the last column, then run
`promptmigrate check --env <env>` again.

The examples use the `dev` environment. Every environment is a local SQLite file, whatever its name is. Exit code `2`
is a usage error: run the command with `--help`.

| Exit | Meaning | Most common cause | Recover with |
|---|---|---|---|
| `1` | generic handled error | `Not initialized`: there is no `.promptmigrate/` directory in this project | `promptmigrate init`, or pass the right directory: `promptmigrate --project <dir> check` |
| `1` | generic handled error | `Environment '<env>' is not declared`: a typo, or a new environment | `promptmigrate env list` to see the names, or `promptmigrate env add <env>` to add one |
| `1` | generic handled error | `Unknown target revision: <target>`: the id is not in this project's history | `promptmigrate history` to list the ids, then run the command again with one of them |
| `3` | invalid source or schema | `Invalid JSON draft <file>`: a syntax error in a draft | Fix the file in `.promptmigrate/drafts/`, then `promptmigrate validate` |
| `3` | invalid source or schema | `Unreadable migration <file>` or `Unsupported format_version in <file>`: a revision file was edited by hand | `git restore .promptmigrate/versions/<file>`, then `promptmigrate validate` |
| `4` | drift or integrity conflict | `Environment drift detected for prompts: <names>`: the SQLite file was changed by something other than PromptMigrate | [Rebuild the environment](#rebuild-a-local-environment) |
| `4` | drift or integrity conflict | `Migration file was modified after apply: <id>`: an applied revision was edited | `git restore .promptmigrate/versions/<file>`. To change a config, edit the draft and run `promptmigrate revision -m "<message>"` |
| `4` | drift or integrity conflict | The same message ending in `line endings only`: a v0 revision was applied, then Git changed its line endings | `promptmigrate restamp --env dev` |
| `5` | lock or storage problem | `Cannot read environment state '<env>'` or `file is not a database`: the SQLite file is corrupt | [Rebuild the environment](#rebuild-a-local-environment) |
| `5` | lock or storage problem | `Permission denied`: your user cannot read or write `.promptmigrate/` | Fix the permissions of the path in the message, then run the command again |

`git restore` brings back the last staged or committed version of the file. If the edit was already committed, restore
from an earlier commit: `git restore --source=<commit> .promptmigrate/versions/<file>`.

`restamp` re-stamps the ledger checksum of each applied v0 revision whose file changed only in line endings. It fails
and writes nothing on any other mismatch.

## Rebuild a local environment

An environment's SQLite file can be built again from the revisions. Move the file away, then apply the history:

```bash
mv .promptmigrate/states/dev.sqlite3 .promptmigrate/states/dev.sqlite3.bak
promptmigrate upgrade head --env dev
promptmigrate check --env dev
```

- If the environment was not at the newest revision, use `promptmigrate upgrade <revision> --env dev` instead.
- The new file starts with a new `events` log. The old one stays in the `.bak` file.
- Changes made directly in the old SQLite file are not carried over. To keep one, put it in the draft and run
  `promptmigrate revision -m "<message>"`.

## See also

- [`CLI_SPEC.md`](CLI_SPEC.md): every command, the exit codes and the error types
- [`MIGRATION_PROTOCOL.md`](MIGRATION_PROTOCOL.md): revision files, v0 and v1 checksums, and drift
- [`CONTRIBUTING.md`](../CONTRIBUTING.md): how to report a problem or send a fix
