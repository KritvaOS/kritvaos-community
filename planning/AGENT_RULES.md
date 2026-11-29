# KritvaOS Agent Implementation Rules

1. Follow `docs/architecture/` and `docs/development/REPOSITORY_STRUCTURE.md`.
2. Treat `kritva-core` R1.0 as a released dependency; do not modify `core/` for normal I3 work.
3. Implement only the approved milestone/task scope.
4. Do not duplicate Core contracts.
5. Device/Endpoint shall not become a competing Core lifecycle engine.
6. Keep I3 transport-neutral; do not introduce I4 Nexus/Edge/EtherCAT abstractions.
7. Every task requires unit, integration where applicable, sanity, and regression verification.
8. Do not declare completion until acceptance criteria and review checklist are satisfied.
9. Record commands, test evidence, and commit hash.
10. Stop for architectural review if a Core API change, requirement ambiguity, or scope expansion is required.
11. Do not commit until tests, sanity, regression, diff review, and acceptance gates pass.
12. Every push command comes with its pull-request text (default). Whenever you give or run a command that pushes a branch, put the PR text in the same instruction: a `gh pr create --draft --base main --head <branch> --title "<type(scope): summary>" --body-file - <<'EOF' ... EOF` block directly after the push, with a body that follows `.github/PULL_REQUEST_TEMPLATE.md` (every heading, with "Not applicable" where it does not apply). Never hand over a push command without it, and never put a `Claude-Session:` line or session link in the PR text.
