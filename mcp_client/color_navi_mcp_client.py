"""Zero-dependency Python 3 stdio JSON-RPC 2.0 client for Color Navi MCP Server.

Copyright (c) 2026 GIRJAESOFT Co., Ltd.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


class McpProtocolError(RuntimeError):
    """Raised when the MCP server returns a JSON-RPC error or closes unexpectedly."""


def find_mcp_executable(explicit_path: str | None = None) -> Path:
    """Locate color_navi_mcp.exe from argument, env var, or common repo paths."""
    candidates: list[Path] = []
    if explicit_path:
        candidates.append(Path(explicit_path))

    env_path = os.environ.get("COLOR_NAVI_MCP_EXE")
    if env_path:
        candidates.append(Path(env_path))

    here = Path(__file__).resolve().parent
    repo_root = here.parent
    candidates.extend(
        [
            repo_root / "release" / "color_navi_mcp.exe",
            here / "color_navi_mcp.exe",
            repo_root
            / "source"
            / "color_navi_mcp"
            / "bin"
            / "x64"
            / "Release"
            / "net9.0-windows"
            / "color_navi_mcp.exe",
            repo_root
            / "source"
            / "color_navi_mcp"
            / "bin"
            / "x64"
            / "Release"
            / "net9.0-windows"
            / "win-x64"
            / "color_navi_mcp.exe",
        ]
    )

    for path in candidates:
        if path.is_file():
            return path

    searched = "\n  - ".join(str(p) for p in candidates)
    raise FileNotFoundError(
        "Could not find color_navi_mcp.exe. Set COLOR_NAVI_MCP_EXE or pass the path explicitly.\n"
        f"Searched:\n  - {searched}"
    )


class ColorNaviMcpClient:
    """Context-managed stdio JSON-RPC 2.0 client for color_navi_mcp.exe."""

    def __init__(
        self,
        exe_path: str | Path | None = None,
        pipe_name: str | None = None,
    ) -> None:
        self.exe_path = find_mcp_executable(str(exe_path) if exe_path else None)
        self.pipe_name = pipe_name
        self._proc: subprocess.Popen[str] | None = None
        self._next_id = 1

    def __enter__(self) -> ColorNaviMcpClient:
        self.start()
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    def start(self) -> None:
        if self._proc is not None:
            return
        cmd = [str(self.exe_path)]
        if self.pipe_name:
            cmd.extend(["--pipe", self.pipe_name])

        self._proc = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            bufsize=1,
        )

    def close(self) -> None:
        if self._proc is None:
            return
        proc = self._proc
        self._proc = None
        try:
            if proc.stdin:
                proc.stdin.close()
            proc.wait(timeout=5)
        except Exception:
            proc.kill()
            proc.wait(timeout=5)
        finally:
            for stream in (proc.stdout, proc.stderr):
                if stream:
                    try:
                        stream.close()
                    except Exception:
                        pass

    def send_notification(self, method: str, params: dict[str, Any] | None = None) -> None:
        if self._proc is None or self._proc.stdin is None:
            raise RuntimeError("MCP client process is not started.")
        payload: dict[str, Any] = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            payload["params"] = params
        self._proc.stdin.write(json.dumps(payload, ensure_ascii=False) + "\n")
        self._proc.stdin.flush()

    def request(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        if self._proc is None or self._proc.stdin is None or self._proc.stdout is None:
            raise RuntimeError("MCP client process is not started.")

        req_id = self._next_id
        self._next_id += 1
        payload: dict[str, Any] = {"jsonrpc": "2.0", "id": req_id, "method": method}
        if params is not None:
            payload["params"] = params

        self._proc.stdin.write(json.dumps(payload, ensure_ascii=False) + "\n")
        self._proc.stdin.flush()

        line = self._proc.stdout.readline()
        if not line:
            stderr_text = ""
            if self._proc.stderr is not None:
                stderr_text = self._proc.stderr.read().strip()
            raise McpProtocolError(
                f"color_navi_mcp.exe closed stdout before responding to '{method}'. stderr={stderr_text!r}"
            )

        msg = json.loads(line)
        if "error" in msg:
            raise McpProtocolError(f"JSON-RPC error on '{method}': {msg['error']}")
        return msg["result"]

    def initialize(self, protocol_version: str = "2024-11-05") -> dict[str, Any]:
        result = self.request(
            "initialize",
            {
                "protocolVersion": protocol_version,
                "capabilities": {},
                "clientInfo": {"name": "color-navi-python-client", "version": "1.0.0"},
            },
        )
        self.send_notification("notifications/initialized")
        return result

    def ping(self) -> dict[str, Any]:
        return self.request("ping")

    def list_tools(self) -> list[dict[str, Any]]:
        return self.request("tools/list")["tools"]

    def call_tool(self, name: str, arguments: dict[str, Any] | None = None) -> tuple[bool, str]:
        res = self.request("tools/call", {"name": name, "arguments": arguments or {}})
        is_error = bool(res.get("isError", False))
        content = res.get("content") or []
        text = content[0].get("text", "") if content else ""
        return is_error, text

    def call_tool_json(self, name: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
        is_error, text = self.call_tool(name, arguments)
        if is_error:
            raise McpProtocolError(f"Tool '{name}' returned error: {text}")
        return json.loads(text)

    def list_resources(self) -> list[dict[str, Any]]:
        return self.request("resources/list")["resources"]

    def read_resource(self, uri: str) -> str:
        contents = self.request("resources/read", {"uri": uri})["contents"]
        return contents[0]["text"]


def _main() -> int:
    exe = sys.argv[1] if len(sys.argv) > 1 else None
    with ColorNaviMcpClient(exe) as client:
        info = client.initialize()
        tools = [t["name"] for t in client.list_tools()]
        palette = client.call_tool_json(
            "recommend_palette",
            {"primary_hex": "#388A8B", "accent_hex": "#F08589", "mode": "light"},
        )
        print(
            json.dumps(
                {
                    "server": info["serverInfo"],
                    "tools": tools,
                    "light_background": palette["light"]["background_hex"],
                    "light_token_count": len(palette["light"]["tokens"]),
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())

