# Toolchain and external dependency exceptions

Kritva-program D-235 (Owner decision Q-OD-04, 2026-12-19), decision 6: external dependencies and toolchains use exact
versions, hashes wherever the installer supports them, a pinned Python patch version in CI, explicit versioned runner
labels where practical, and container images pinned by digest where supported. Where that is not possible, the
limitation is recorded here. This register is part of the integration manifest's change control: changing it needs the
Owner's approval. It records facts as of 2026-12-19; it approves nothing by itself.

## Pull requests that apply decision 6

| Repository | Pull request | What it pins |
|---|---|---|
| kritva-core | KritvaOS/kritva-core#46 | runners, Python 3.12.16, gcovr and jsonschema with hashes, gitleaks hash |
| kritvaos-community | #83 | runners, Python 3.12.16, base image digest, jsonschema with hashes, gitleaks hash |
| kritva-sense | KritvaOS/kritva-sense#102 | runners, Python 3.12.16, gitleaks hash |
| kritva-mind | KritvaOS/kritva-mind#68 | runners, Python 3.12.16, gitleaks hash |
| kritva-motion | KritvaOS/kritva-motion#96 | runners, Python 3.12.16, test packages with hashes (rpds-py 2026.9.1), gitleaks hash |
| kritva-skill | KritvaOS/kritva-skill#64 | runners, Python 3.12.16, gitleaks hash |
| kritva-sdk | KritvaOS/kritva-sdk#45 | runners, Python 3.12.16 and 3.13.18, jsonschema 4.26.0 and mypy with hashes, gitleaks hash |
| kritva-sim | KritvaOS/kritva-sim#33 | runners, Python 3.12.16, conformance packages with hashes (rpds-py 2026.9.1), gitleaks hash |
| kritva-standard | KritvaOS/kritva-standard#27 | runners, Python 3.12.16, test packages with hashes, gitleaks hash |
| kritva-program | KritvaOS/kritva-program#329 | runners, Python 3.12.16, the shared workflow templates, gitleaks hash |

The toolchain baseline in [manifest.json](manifest.json) describes CI once these merge.

## Exceptions

| ID | What | Why it cannot be pinned further | What is pinned instead |
|---|---|---|---|
| TX-01 | The CPython build that `actions/setup-python` downloads | setup-python takes a version, not a hash; it fetches the build from its own release manifest | The exact patch release (3.12.16; 3.13.18 in the kritva-sdk matrix) and the action itself by commit SHA |
| TX-02 | GitHub-hosted runner images | A runner label names an Ubuntu release, but GitHub updates the image under it (weekly image versions) and offers no digest pin | Versioned labels instead of `ubuntu-latest`: `ubuntu-26.04` (what `ubuntu-latest` resolved to on 2026-12-19) and `ubuntu-24.04` where a job already named it |
| TX-03 | Tools that come with the runner image: the compilers and gcov used by kritva-core's jobs (g++ 15.2.0 on ubuntu-26.04), cmake, git, curl | They are part of the image (TX-02) | The versioned label; kritva-core's coverage job prints the g++ and gcov versions its floor depends on |
| TX-04 | The Python that kritva-core's coverage job uses for its gcovr virtual environment | It is the image's own `python3`, not setup-python | gcovr and its packages are installed by hash; every published file's hash is recorded, so any interpreter version installs the same packages |
| TX-05 | Platform coverage of the hashes in kritva-skill's `tests/contract/requirements.txt` | It records one file hash per package (the Linux CPython 3.12 wheels), so it installs only on that platform | Exact versions and hashes; the CI platform matches. The other repositories record every published file's hash |
| TX-06 | The gitleaks hash | The release publishes one tarball per platform; only the Linux x64 one is used | Version 8.18.4 and the SHA-256 of that tarball |
| TX-07 | The tag check of the integration manifest | It reads the pinned repositories' tags with `git ls-remote`, so it needs GitHub to be reachable | Nothing is fetched into a build; an unreachable remote fails the check rather than passing it |
| TX-08 | Two runner releases in use | kritvaos-community's builds, toolchain validation, integration jobs and light check (`Preflight`) run on `ubuntu-24.04`; every other job runs on `ubuntu-26.04`. The light check builds with the runner's own compiler and CMake (TX-02, TX-03), not in the development container. Moving either changes what CI builds | Recorded, not changed; choosing one release is an Owner decision |

## Not covered yet

- Private repositories are not in this round.
- Local installs outside CI (`make` targets, developer machines) use the same hashed files where a repository documents them, but are not enforced.
