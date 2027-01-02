"""End-to-end test suite for Color Navi MCP Server (color_navi_mcp.exe).

Run from mcp_client/:
    python -m unittest discover -s tests -v

Optional environment variables:
    COLOR_NAVI_MCP_EXE          Explicit path to color_navi_mcp.exe
    COLOR_NAVI_TEST_LIVE_STUDIO Set to "1" to assert live IPC sync with a running
                                color_navi_studio.exe window.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

MCP_CLIENT_DIR = Path(__file__).resolve().parent.parent
if str(MCP_CLIENT_DIR) not in sys.path:
    sys.path.insert(0, str(MCP_CLIENT_DIR))

from color_navi_mcp_client import ColorNaviMcpClient, find_mcp_executable  # noqa: E402


class TestColorNaviMcpE2E(unittest.TestCase):
    """End-to-end verification of the local stdio MCP server binary."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.exe_path = find_mcp_executable()

    def test_01_handshake_tools_and_resources(self) -> None:
        with ColorNaviMcpClient(self.exe_path) as client:
            init = client.initialize()
            self.assertEqual(init["serverInfo"]["name"], "color-navi-mcp")
            self.assertEqual(client.ping(), {})

            tools = {t["name"] for t in client.list_tools()}
            self.assertEqual(
                tools,
                {
                    "recommend_palette",
                    "recommend_from_logo",
                    "resolve_controls",
                    "export_tokens",
                    "import_tokens",
                    "check_contrast",
                    "studio_get_state",
                    "studio_apply_state",
                    "demo_image",
                },
            )

            resources = {r["uri"] for r in client.list_resources()}
            self.assertEqual(
                resources,
                {"color-navi://psychology-wheel", "color-navi://templates"},
            )

            wheel = json.loads(client.read_resource("color-navi://psychology-wheel"))
            self.assertEqual(len(wheel["sectors"]), 8)

            templates = json.loads(client.read_resource("color-navi://templates"))
            self.assertGreaterEqual(len(templates["templates"]), 11)

    def test_02_recommend_palette_and_error_handling(self) -> None:
        with ColorNaviMcpClient(self.exe_path) as client:
            client.initialize()
            data = client.call_tool_json(
                "recommend_palette",
                {"primary_hex": "#388A8B", "accent_hex": "#F08589", "mode": "both"},
            )
            self.assertEqual(data["primary_hex"], "#388A8B")
            self.assertEqual(data["accent_hex"], "#F08589")
            self.assertEqual(len(data["light"]["tokens"]), 16)
            self.assertEqual(len(data["dark"]["tokens"]), 16)
            self.assertEqual(
                data["light"]["tokens"]["surface_selected_color"]["hex"], "#388A8B"
            )

            is_err, err_text = client.call_tool(
                "recommend_palette",
                {"primary_hex": "INVALID", "accent_hex": "#F08589"},
            )
            self.assertTrue(is_err)
            self.assertIn("Invalid", err_text)

    def test_03_recommend_from_logo_svg(self) -> None:
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
            '<rect x="0" y="0" width="75" height="100" fill="#2563EB" />'
            '<circle cx="82" cy="50" r="16" fill="#F59E0B" />'
            "</svg>"
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            svg_path = Path(tmpdir) / "sample_logo.svg"
            svg_path.write_text(svg, encoding="utf-8")

            with ColorNaviMcpClient(self.exe_path) as client:
                client.initialize()
                res = client.call_tool_json(
                    "recommend_from_logo", {"file_path": str(svg_path)}
                )
                self.assertEqual(res["primary_hex"], "#2563EB")
                self.assertEqual(res["accent_hex"], "#F59E0B")
                self.assertFalse(res["was_accent_synthesized"])
                self.assertEqual(len(res["light"]["tokens"]), 16)

    def test_04_resolve_controls_and_unsafe_state_filtering(self) -> None:
        with ColorNaviMcpClient(self.exe_path) as client:
            client.initialize()
            res = client.call_tool_json(
                "resolve_controls",
                {
                    "primary_hex": "#388A8B",
                    "accent_hex": "#F08589",
                    "mode": "light",
                    "layer0": "darker",
                    "layer12": "keep",
                    "layer3": "lighter",
                    "delta_l": 0.04,
                    "control_ids": ["button", "combobox"],
                    "added_states": {
                        "button": ["pressed", "__proto__", "constructor", "class"]
                    },
                },
            )
            self.assertEqual(set(res["controls"].keys()), {"button", "combobox"})
            btn_states = res["controls"]["button"]
            self.assertIn("active", btn_states)
            self.assertIn("pressed", btn_states)
            self.assertNotIn("__proto__", btn_states)
            self.assertNotIn("constructor", btn_states)
            self.assertNotIn("class", btn_states)

    def test_05_export_import_roundtrip_all_formats_and_atomic_write(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            with ColorNaviMcpClient(self.exe_path) as client:
                client.initialize()
                for fmt, ext in [
                    ("json", ".json"),
                    ("css", ".css"),
                    ("ts", ".ts"),
                    ("xaml", ".xaml"),
                    ("cpp", ".h"),
                ]:
                    with self.subTest(format=fmt):
                        out_file = Path(tmpdir) / f"color_navi_tokens{ext}"
                        save_info = client.call_tool_json(
                            "export_tokens",
                            {
                                "format": fmt,
                                "primary_hex": "#388A8B",
                                "accent_hex": "#F08589",
                                "mode": "light",
                                "added_states": {"button": ["pressed"]},
                                "output_path": str(out_file),
                            },
                        )
                        self.assertTrue(out_file.is_file())
                        self.assertGreater(save_info["byte_length"], 200)

                        restored = client.call_tool_json(
                            "import_tokens", {"file_path": str(out_file)}
                        )
                        self.assertEqual(restored["primary_hex"], "#388A8B")
                        self.assertEqual(restored["accent_hex"], "#F08589")

    def test_06_check_contrast_and_xxe_security(self) -> None:
        with ColorNaviMcpClient(self.exe_path) as client:
            client.initialize()
            wcag = client.call_tool_json(
                "check_contrast",
                {
                    "foreground_hex": "#D0D0D0",
                    "background_hex": "#FFFFFF",
                    "min_ratio": 4.5,
                },
            )
            self.assertFalse(wcag["passes_aa_normal"])
            self.assertGreaterEqual(wcag["adjusted_contrast_ratio"], 4.5)

            xxe_xaml = (
                '<?xml version="1.0"?>'
                '<!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///C:/Windows/win.ini">]>'
                '<ResourceDictionary><Color x:Key="ColorNavi_Primary">#388A8B</Color></ResourceDictionary>'
            )
            is_err, _ = client.call_tool(
                "import_tokens", {"content": xxe_xaml, "format": "xaml"}
            )
            self.assertTrue(is_err)

    def test_07_studio_ipc_state_probe_and_optional_live_sync(self) -> None:
        with ColorNaviMcpClient(self.exe_path) as client:
            client.initialize()
            probe = client.call_tool_json("studio_get_state")
            self.assertIn("connected", probe)

            require_live = os.environ.get("COLOR_NAVI_TEST_LIVE_STUDIO") == "1"
            if require_live:
                self.assertTrue(
                    probe["connected"],
                    "COLOR_NAVI_TEST_LIVE_STUDIO=1 requires color_navi_studio.exe to be running.",
                )

            if probe["connected"]:
                original = probe["state"]
                try:
                    applied = client.call_tool_json(
                        "studio_apply_state",
                        {
                            "primary_hex": "#1D4ED8",
                            "accent_hex": "#EC4899",
                            "active_mode": "dark",
                            "source_note": "Python E2E test",
                        },
                    )
                    self.assertTrue(applied["ok"])
                    self.assertEqual(applied["state"]["primary_hex"], "#1D4ED8")
                    self.assertEqual(applied["state"]["accent_hex"], "#EC4899")
                    self.assertEqual(applied["state"]["active_mode"], "dark")
                finally:
                    # Restore original studio colors after live test
                    if original:
                        client.call_tool_json(
                            "studio_apply_state",
                            {
                                "primary_hex": original.get("primary_hex"),
                                "accent_hex": original.get("accent_hex"),
                                "active_mode": original.get("active_mode"),
                                "source_note": "Restored after Python E2E test",
                            },
                        )

    def test_08_demo_image_isolated_capture_and_backup(self) -> None:
        """Verify isolated off-screen Studio capture, FFmpeg GIF/MP4 encoding, and backup rotation."""
        with tempfile.TemporaryDirectory() as tmpdir:
            out_dir = Path(tmpdir)
            # Pre-seed an existing hero.png to verify backup creation
            (out_dir / "hero.png").write_bytes(b"OLD_HERO_BYTES")

            with ColorNaviMcpClient(self.exe_path) as client:
                client.initialize()
                res = client.call_tool_json(
                    "demo_image",
                    {
                        "output_dir": str(out_dir),
                        "width": 1280,
                        "height": 900,
                        "include_gif": True,
                        "include_mp4": True,
                    },
                )
                hero_file = Path(res["hero_path"])
                gif_file = Path(res["gif_path"])
                mp4_file = Path(res["mp4_path"])

                self.assertTrue(hero_file.is_file())
                self.assertTrue(gif_file.is_file())
                self.assertTrue(mp4_file.is_file())
                self.assertGreater(hero_file.stat().st_size, 10_000)
                self.assertGreater(gif_file.stat().st_size, 10_000)
                self.assertGreater(mp4_file.stat().st_size, 10_000)
                self.assertGreaterEqual(len(res["backups"]), 1)
                self.assertTrue(Path(res["backups"][0]).is_file())
                self.assertEqual(Path(res["backups"][0]).read_bytes(), b"OLD_HERO_BYTES")


if __name__ == "__main__":
    unittest.main()

