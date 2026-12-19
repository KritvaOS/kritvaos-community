# ============================================================================
# Kritva Development Container
# ============================================================================
#
# Purpose:
#   Canonical development environment for Kritva v0.1.
#
# Source of truth:
#   toolchain/VERSIONS.yaml
#
# Principle:
#   Host machines provide Git + Docker.
#   Development tools are provided by this container.
#
# ============================================================================

# The base image is pinned by digest (kritva-program D-235): the multi-architecture index of ubuntu:24.04 that CI's
# Toolchain Validation resolved on 2026-12-19. Moving it is a reviewed change; the apt snapshot below pins packages.
FROM ubuntu:24.04@sha256:b70dd3c4c01054b2d52f59986b17a9b070612a0a8eee1bc8a8dde885bd120e18

ARG DEBIAN_FRONTEND=noninteractive

# ----------------------------------------------------------------------------
# Basic environment
# ----------------------------------------------------------------------------

ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8

ENV DEBIAN_FRONTEND=noninteractive

# Keep the base-image package set reproducible. Bump this snapshot deliberately
# when refreshing the development container's Ubuntu package baseline.
ARG UBUNTU_SNAPSHOT=20261216T000000Z

# Prevent interactive prompts during package installation. A dated Ubuntu
# snapshot keeps package indexes and archives immutable and consistent; the
# retry loop remains as protection against transient transport failures.
# The snapshot service is HTTPS only and the base image has no CA certificates,
# so ca-certificates is installed from the normal archive before the snapshot
# is switched on; without it apt cannot verify snapshot.ubuntu.com.
RUN set -eu; \
    bootstrapped=0; \
    for attempt in 1 2 3; do \
        echo "CA certificate bootstrap attempt ${attempt}/3"; \
        rm -rf /var/lib/apt/lists/*; \
        if apt-get -o Acquire::Retries=3 update && \
           apt-get -o Acquire::Retries=3 install -y --no-install-recommends ca-certificates; then \
            bootstrapped=1; \
            break; \
        fi; \
        if [ "${attempt}" -lt 3 ]; then sleep 10; fi; \
    done; \
    test "${bootstrapped}" -eq 1; \
    sed -i "/^Suites:/a Snapshot: ${UBUNTU_SNAPSHOT}" /etc/apt/sources.list.d/ubuntu.sources; \
    installed=0; \
    for attempt in 1 2 3; do \
        echo "APT install attempt ${attempt}/3"; \
        apt-get clean; \
        rm -rf /var/lib/apt/lists/*; \
        if apt-get -o Acquire::Retries=3 \
                   -o Acquire::http::No-Cache=true \
                   -o Acquire::https::No-Cache=true update && \
           apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
               ca-certificates \
               curl \
               wget \
               git \
               sudo \
               bash \
               vim \
               nano \
               less \
               file \
               tree \
               unzip \
               zip \
               pkg-config \
               build-essential \
               cmake \
               ninja-build \
               clang \
               clang-format \
               clang-tidy \
               lldb \
               gdb \
               python3 \
               python3-pip \
               python3-venv \
               python3-yaml \
               shellcheck; then \
            installed=1; \
            break; \
        fi; \
        if [ "${attempt}" -lt 3 ]; then \
            echo "APT update/install failed; clearing package lists and retrying."; \
            sleep 10; \
        fi; \
    done; \
    test "${installed}" -eq 1; \
    rm -rf /var/lib/apt/lists/*


# ----------------------------------------------------------------------------
# Kritva developer user
# ----------------------------------------------------------------------------

ARG USERNAME=kritvaos

RUN if id -u ${USERNAME} >/dev/null 2>&1; then \
        echo "User ${USERNAME} already exists"; \
    else \
        groupadd ${USERNAME} && \
        useradd \
            --gid ${USERNAME} \
            --create-home \
            --shell /bin/bash \
            ${USERNAME}; \
    fi && \
    echo "${USERNAME} ALL=(root) NOPASSWD:ALL" \
        > /etc/sudoers.d/${USERNAME} && \
    chmod 0440 /etc/sudoers.d/${USERNAME}

# ----------------------------------------------------------------------------
# Python environment
# ----------------------------------------------------------------------------

RUN python3 --version && \
    python3 -m pip --version || true

# PyYAML is required by scripts/check_toolchain.py.
#
# Ubuntu's python3-yaml package is installed above to keep the base image
# compatible with Ubuntu's externally-managed Python environment.
#
# Additional Python dependencies should be introduced through a dedicated
# Kritva requirements/lock file when required.
RUN python3 -c "import yaml; print('PyYAML:', yaml.__version__)"

# ----------------------------------------------------------------------------
# Workspace
# ----------------------------------------------------------------------------

WORKDIR /workspaces/KritvaOS

RUN chown -R ${USERNAME}:${USERNAME} /workspaces

USER ${USERNAME}

# ----------------------------------------------------------------------------
# Shell defaults
# ----------------------------------------------------------------------------

RUN echo 'export TERM=${TERM:-xterm-256color}' >> /home/${USERNAME}/.bashrc && \
    echo 'cd /workspaces/KritvaOS' >> /home/${USERNAME}/.bashrc

# ----------------------------------------------------------------------------
# Default command
# ----------------------------------------------------------------------------

CMD ["/bin/bash"]
