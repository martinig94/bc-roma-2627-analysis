"""Fatigue page: built from data/fatigue/fatigue.json, absent without it. Synthetic data, no network."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "notebooks"))

import fatigue_page  # noqa: E402


def test_no_page_without_the_data_file(tmp_path: Path) -> None:
    assert fatigue_page.page_html(tmp_path) is None


def test_page_embeds_the_data_without_closing_its_script(tmp_path: Path) -> None:
    data = {"games": 2, "subjects": [{"name": "A </script> B"}]}
    (tmp_path / "fatigue").mkdir()
    (tmp_path / fatigue_page.DATA_FILE).write_text(json.dumps(data), encoding="utf-8")
    html = fatigue_page.page_html(tmp_path)
    embedded = html.split('id="fq-data">')[1].split("</script>")[0]
    assert json.loads(embedded) == data
    assert "__DATA__" not in html
