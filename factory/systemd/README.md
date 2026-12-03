# systemd units (Phase 3)

One VM, no k8s. Adjust `WorkingDirectory` / paths to your checkout.

```bash
sudo cp factory/systemd/factory-drain.* /etc/systemd/system/
# edit WorkingDirectory + EnvironmentFile paths
sudo systemctl daemon-reload
sudo systemctl enable --now factory-drain.timer
systemctl list-timers | grep factory
journalctl -u factory-drain.service -n 50
```

Manual:

```bash
factory/bin/drain --plan
factory/bin/drain --once --create --kick --max 0   # parallel up to concurrency
```

Claude-resolved jobs need `FACTORY_DRAIN_CLAUDE_CMD` (see `factory/bin/drain-claude-kick.example`).

`job.json` remains the only job ledger — the timer just wakes `drain`.
