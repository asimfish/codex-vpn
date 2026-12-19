# Contributing

Keep this project read-only by default. Discuss any new remote-control or credential boundary before implementation. Use synthetic addresses from the documentation ranges in fixtures. Never include real subscriptions, device addresses or captured private logs.

Run Python tests and Worker handler tests as documented in README; compile Swift for native changes. Add a regression test when changing status semantics, authentication or attribution. Declare live checks separately from mocks. Do not claim CI passed until its run completes.

Source layout:

- `codex_vpn/`: configuration, local/SSH sampling, evidence, CLI and loopback dashboard.
- `Sources/main.swift`: native macOS widget.
- `scripts/`: build/install, uninstall and bundled collector.
- `online/`: optional independent Cloudflare Worker + D1 service.
- `tests/`: deterministic unit and handler tests.

The compact exit dot and Codex marker intentionally represent different claims. Preserve the unknown/stale states; never make them green to reduce visual noise.

## Release workflow

1. Start from the default branch. Send focused PRs with synthetic fixtures.
   Port reusable behavior individually from deployments. Exclude inventories,
   private endpoints, route changes, account data and copied deployment trees.
2. Keep both READMEs and the [reproduction guide](docs/REPRODUCE.md) in sync.
   For a version change update pyproject.toml, codex_vpn/__init__.py and the
   macOS bundle version in scripts/install_macos.py.
3. Run `sh scripts/verify.sh` and `node --test tests/worker.test.mjs`.
   Check the macOS job and inspect the staged diff for private data.
4. After checks pass, tag the tested default-branch commit. Publish release
   notes with supported platforms, validation scope and rollback instructions.
   From a fresh clone repeat the pinned demo, then update deployment pins.
   Never retarget an existing tag.
