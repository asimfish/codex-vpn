# Reproduce a version / 固定版本复现

For a comparison, use the same tag on the hub and every SSH host. Record the
commit printed below with your results. The demo needs only Git and Python 3.9+
to get started. After cloning, all demo traffic stays on loopback.

在监控机和远端使用同一个版本，记录提交号。下载完成后，演示只访问本机回环地址。
在 macOS 或 Linux 的空目录执行以下命令。

```sh
git clone --branch v0.2.0 --depth 1 https://github.com/asimfish/codex-vpn.git
cd codex-vpn
git rev-parse HEAD
python3 -m codex_vpn demo --port 8877
```

Visit <http://127.0.0.1:8877/>. In another terminal / 在另一个终端核对结果：

```sh
curl --noproxy '*' -fsS http://127.0.0.1:8877/api/status | python3 -c '
import json, sys
s = json.load(sys.stdin)
assert s["demo"] is True
assert [d["status"] for d in s["devices"]] == ["ok", "mismatch", "stale"]
print("DEMO_OK")'
```

| Device / 设备 | Expected / 预期 | Reason / 原因 |
| --- | --- | --- |
| Laptop | ok | Both observations match 203.0.113.10 / 双源吻合 |
| Build server | mismatch | 198.51.100.8 differs from target / 出口不符 |
| Idle host | stale | 120 seconds old / 超过 100 秒 |

Press Ctrl+C to stop. Demo timestamps are generated per response. No account or
model traffic is involved. For live sampling follow the [English](../README.md#quick-start)
or [Chinese](../README_CN.md#单机从零运行) instructions from the init step.
For SSH, run agent-install again on each host after changing versions.

按 Ctrl+C 停止。每次请求会重新生成时间戳。演示只验证安装、面板和状态判断。
实测需填写自己的节点、出口和控制器参数。切换版本后需在每个远端重新安装采集器。

## Tests / 自测

```sh
sh scripts/verify.sh
node --test tests/worker.test.mjs
```

The first command requires Python with venv and pip, and access to build
dependencies (setuptools). It runs unit and loopback tests, builds a wheel,
installs it in a temporary environment and launches the packaged demo outside
the checkout. Look for `Installed dashboard and isolated CLI passed.`
The second requires Node 22+ and tests the optional Worker with mocked storage.

第一条命令需要 venv、pip 和构建依赖下载权限。它会从临时环境启动安装好的面板。
第二条使用 Node 22+ 和模拟存储。原生 macOS 自测见[开发说明](../README.md#development-and-verification)。

To change a pinned version, fetch tags and use `git switch --detach TAG` with
a verified release tag in a clean checkout. Keep a record of the previous tag
for rollback. A detached checkout does not track the default branch.

固定版本不使用 git pull。先保存本地改动，执行 `git fetch --tags`，再用
`git switch --detach TAG` 切换到已验证的标签。回滚时使用原标签并重装对应组件。
