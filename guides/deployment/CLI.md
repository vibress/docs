# Vibress CLI (`@vibress/cli`)

Production operator CLI for managing self-hosted Vibress deployments.

## Supported Platforms

- Linux (`x86_64` / `amd64`, `aarch64` / `arm64`) with Node.js 24+ and Docker Engine 24+ / Compose v2
- macOS (`arm64`, `x86_64`) for local operator workflows and Docker Desktop

## Quick Start (English)

```sh
npm install -g @vibress/cli
vibress install
```

- Default installation directory: **`~/vibress-instance`** (never overwrites `$HOME` or existing git repositories).
- Default local URL: **`http://localhost:7777`** (Admin setup: **`http://localhost:7777/admin/setup`**).
- Multiple isolated installations are supported automatically via unique persisted `COMPOSE_PROJECT_NAME` values in `.env` (`0600`). Existing legacy installations without `COMPOSE_PROJECT_NAME` retain `vibress-prod`.
- Retrieve the setup key later in an interactive local terminal only when setup is incomplete: `vibress setup-token` (refuses `--json`, non-TTY, and CI).

## بالعربية — البدء السريع

```sh
npm install -g @vibress/cli
vibress install --lang ar
```

- مجلد التثبيت الافتراضي: **`~/vibress-instance`**.
- الرابط المحلي الافتراضي: **`http://localhost:7777`** (إعداد لوحة التحكم: **`http://localhost:7777/admin/setup`**).
- لعرض مفتاح الإعداد لاحقًا في طرفية محلية تفاعلية فقط: `vibress setup-token`.

## Commands

| Command | Description | Destructive / Lock |
|---|---|---|
| `vibress install` | Run verified installation in `~/vibress-instance` (or `--dir`, `--port`, `--lang`) | Locked |
| `vibress setup-token` | Display `VIBRESS_SETUP_TOKEN` in interactive local TTY when setup is incomplete | Read-only (TTY only) |
| `vibress setup` | Generate `0600` `.env` with cryptographic secrets | Locked |
| `vibress start` / `stop` / `restart` | Manage production Docker Compose services | Locked |
| `vibress status` | Show container health (`--json` supported) | Read-only |
| `vibress logs` | Stream or tail service logs (`--service`, `--tail`, `--follow`) | Read-only |
| `vibress doctor` | Verify OS/arch, Node, Docker, Compose, disk, memory, `.env` | Read-only |
| `vibress update` | Backup, pull verified images, and restart | Locked |
| `vibress backup` | Create checksummed database & content backup | Locked |
| `vibress restore <archive>` | Restore from backup archive (requires `--yes`) | Locked + `--yes` |
| `vibress rollback` | Restore latest pre-upgrade backup (requires `--yes`) | Locked + `--yes` |
| `vibress config` | `validate`, `get <KEY>` (secrets masked), `set <KEY> <VAL>` | `set` locked |
| `vibress version` | Print CLI, Node, and platform version (`--json` supported) | Read-only |
| `vibress uninstall` | Stop stack; preserves volumes unless `--purge-data --yes` | Locked + `--yes` |

## Exit Codes

- `0`: Success
- `1`: Runtime / command error
- `2`: Usage / validation / missing `--yes` confirmation
- `3`: Concurrent operation lock held (`.vibress.lock`)
- `4`: System prerequisite / configuration check failed (`doctor`, `config validate`)
