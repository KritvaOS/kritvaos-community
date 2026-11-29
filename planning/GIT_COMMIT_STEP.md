# Planning Git Commit Standard

Task commits shall be atomic, reviewed, test-complete, and use the milestone/task convention documented in the active milestone's `GIT_COMMIT_STEP.md`.

Every push command comes with its pull-request text (default). Whenever you give or run a command that pushes a branch, put the PR text in the same instruction: a `gh pr create --draft --base main --head <branch> --title "<type(scope): summary>" --body-file - <<'EOF' ... EOF` block directly after the push, with a body that follows `.github/PULL_REQUEST_TEMPLATE.md` (every heading, with "Not applicable" where it does not apply). Never hand over a push command without it, and never put a `Claude-Session:` line or session link in the PR text.
