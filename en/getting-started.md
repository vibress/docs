# Getting started with Vibress

Vibress is a self-hosted publishing platform. Choose an explicit supported release and read its [release notes](https://github.com/vibress/vibress/releases) before deploying. The distribution candidate is not an authorized production release; use the current release's [self-hosting instructions](https://github.com/vibress/vibress/blob/main/docs/deployment/SELF_HOSTING.md), not an unreviewed development branch.

## Before installation

Prepare a supported Linux host, Docker Engine and Compose v2, persistent storage, a domain and HTTPS reverse proxy as appropriate. For the forthcoming signed distribution, additional tools such as Bash, curl, OpenSSL, Cosign and checksum utilities must be checked against the accepted installer contract. Node.js-free installation is a design target; the current CLI candidate uses Node.js. Do not assume either a binary or npm package is published.

## After installation

Complete the initial administrator setup via the documented setup flow. Restrict access to secrets and configuration, verify service health, and arrange tested backups before upgrades. Follow release-specific migration and rollback instructions. Do not expose PostgreSQL or Redis publicly.

## Get help

- [Core self-hosting](https://github.com/vibress/vibress/blob/main/docs/deployment/SELF_HOSTING.md)
- [Core releases](https://github.com/vibress/vibress/releases)
- [Security policy](https://github.com/vibress/vibress/blob/main/SECURITY.md)

[العربية](../ar/getting-started.md)
