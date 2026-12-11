"""Compare or refresh the public input schemas from the catalog XCTest attachment."""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def export_catalog(result: Path) -> list[dict]:
    with tempfile.TemporaryDirectory() as directory:
        subprocess.run(["xcrun", "xcresulttool", "export", "attachments", "--path", str(result),
                        "--test-id", "AgentAccessMCPTests/testPublicToolCatalog()",
                        "--output-path", directory], check=True, stdout=subprocess.DEVNULL)
        dest = Path(directory)
        manifest = json.loads((dest / "manifest.json").read_text())
        files = [dest / a["exportedFileName"] for test in manifest for a in test["attachments"]
                 if a["suggestedHumanReadableName"].startswith("worthtrail-mcp-tools")]
        if len(files) != 1:
            raise ValueError("Expected one tools/list attachment from testPublicToolCatalog")
        raw = json.loads(files[0].read_text())
    fields = ("name", "inputSchema", "annotations")
    return [{key: tool[key] for key in fields} for tool in sorted(raw, key=lambda t: t["name"])]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xcresult", type=Path)
    parser.add_argument("--write", action="store_true", help="Refresh reviewed release snapshot (default is compare)")
    args = parser.parse_args()
    target = ROOT / "content/mcp-tools.json"
    catalog = export_catalog(args.xcresult)
    if args.write:
        target.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    elif json.loads(target.read_text()) != catalog:
        raise SystemExit("Public tool catalog differs from tools/list")
    reads = sum(t["annotations"]["readOnlyHint"] for t in catalog)
    print(f"Matched {len(catalog)} tools ({reads} read, {len(catalog) - reads} write)")


if __name__ == "__main__":
    main()
