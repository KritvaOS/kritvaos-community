# KOS-I4 Git Commit Step

For each task: inspect diff -> Debug/Release build -> unit/integration/sanity -> I2 regression -> I3 regression -> ASan -> UBSan -> mutation/fault injection -> review acceptance evidence -> one atomic commit.

Commit format: `KOS-I4 I4-00N <imperative description>`.

Record SHA in the task acceptance file and CHANGELOG. Do not squash task commits. Do not modify Core R1.0.

Every push command comes with its pull-request text (default). Whenever you give or run a command that pushes a branch, put the PR text in the same instruction: a `gh pr create --draft --base main --head <branch> --title "<type(scope): summary>" --body-file - <<'EOF' ... EOF` block directly after the push, with a body that follows `.github/PULL_REQUEST_TEMPLATE.md` (every heading, with "Not applicable" where it does not apply). Never hand over a push command without it, and never put a `Claude-Session:` line or session link in the PR text.
