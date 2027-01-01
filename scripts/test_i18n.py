"""Regression tests: add and remove a locale without changing application code."""
from __future__ import annotations

import contextlib
import io
import json
import pathlib
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import i18n
import export
import render
from build import build_directory, build_readmes
from dataset import load_hydrated_dataset, load_platform_docs
from i18n_sync import init_locale
from smoke_exports import smoke_exports
from validate import validate_locales

ROOT = pathlib.Path(__file__).resolve().parent.parent


class LocaleIntegrationTest(unittest.TestCase):
    def test_hyphenated_locale_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            for dirname in ("data", "locales", "scripts", "schema"):
                shutil.copytree(ROOT / dirname, root / dirname, ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copyfile(ROOT / "GUIDE.md", root / "GUIDE.md")
            lang = "pt-BR"
            initial_langs = i18n.list_locales(root)
            # Future real locales must not conflict with this synthetic test locale.
            if lang in initial_langs:
                lang = "qaa-XT"
            init_locale(root, lang)
            locale = root / "locales" / lang

            def read(path):
                return json.loads(path.read_text(encoding="utf-8"))

            def write(path, data):
                path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

            ui_path = locale / "ui.json"
            ui = read(ui_path)
            ui["_meta"].update(native_name="Teste de idioma", english_name="Test language")
            ui["icons"]["coins"] = "Recompensa de teste"
            ui["recognition"]["thanks"] = "Agradecimento de teste"
            ui["reward"]["paid"] = "Pagamento de teste"
            ui["safe_harbor"]["explicit"] = "Explícito de teste"
            ui["pages"]["country_index"]["title"] = "Índice de teste"
            write(ui_path, ui)
            country = read(root / "data/countries.json")[0]
            other_country = read(root / "data/countries.json")[1]
            cc = country["country_code"]
            cdoc = read(locale / "countries.json")
            cdoc["entries"][cc] = "País de teste"
            cdoc["_hashes"][cc] = i18n.short_hash(country["name"])
            write(locale / "countries.json", cdoc)

            dnt = read(root / "data/do-not-test.json")[0]
            ddoc = read(locale / "do-not-test.json")
            ddoc["entries"][dnt["id"]] = "Resumo de teste"
            ddoc["_hashes"][dnt["id"]] = i18n.short_hash(dnt["summary"])
            write(locale / "do-not-test.json", ddoc)

            # Add one real source-key overlay and leave thousands untranslated.
            shard, entry = next(
                (path, p) for path in sorted((root / "data/self-hosted").glob("*.json"))
                for p in read(path) if p.get("notes") and p.get("restriction")
            )
            write(locale / "self-hosted" / shard.name, {
                "_meta": {"lang": lang, "schema_version": "1", "country_code": entry["country_code"]},
                "entries": {entry["id"]: {"notes": "Nota de teste", "restriction": "Restrição de teste"}},
                "_hashes": {entry["id"]: {"notes": i18n.short_hash(entry["notes"]),
                                          "restriction": i18n.short_hash(entry["restriction"]["description"])}},
            })
            self.assertEqual(validate_locales(root), [])
            subprocess.run([sys.executable, str(root / "scripts/validate.py"), "data"], cwd=root, check=True)
            subprocess.run([sys.executable, str(root / "scripts/i18n_sync.py"),
                            "--lang", "all", "--check"], check=True)
            programs, countries, warnings = load_hydrated_dataset(root)
            build_directory(root, programs, countries, warnings)
            build_readmes(root, programs, countries, warnings, load_platform_docs(root))
            self.assertEqual(i18n.list_locales(root), i18n.ordered_locales([*initial_langs, lang]))
            self.assertEqual(render.icon_label("coins", lang, root), "Recompensa de teste")
            self.assertEqual(render.recognition_label("thanks", lang, root), "Agradecimento de teste")
            self.assertEqual(render.reward_label("paid", lang, root), "Pagamento de teste")
            self.assertEqual(render.safe_harbor_label("explicit", lang, root), "Explícito de teste")

            pages = root / "directory/self-hosted" / lang
            self.assertIn("Índice de teste", (pages / "README.md").read_text())
            self.assertIn("País de teste", (pages / f"{country['slug']}.md").read_text())
            self.assertIn(other_country["name"], (pages / f"{other_country['slug']}.md").read_text())
            self.assertIn("../../../GUIDE.md", (pages / "README.md").read_text())
            self.assertIn("../../GUIDE.md", (locale / "README.md").read_text())
            self.assertIn("Restrição de teste", (pages / f"{next(c['slug'] for c in countries if c['country_code'] == entry['country_code'])}.md").read_text())
            self.assertIn("Resumo de teste", (root / f"directory/do-not-test-{lang}.md").read_text())
            for code in initial_langs:
                readme = root / "README.md" if code == "en" else root / "locales" / code / "README.md"
                self.assertIn("Teste de idioma", readme.read_text())
                for page in (root / "directory/self-hosted" / code).glob("*.md"):
                    self.assertIn(f"[Teste de idioma](../{lang}/{page.name})", page.read_text())
                suffix = "" if code == "en" else f"-{code}"
                self.assertIn(f"[Teste de idioma](do-not-test-{lang}.md)",
                              (root / f"directory/do-not-test{suffix}.md").read_text())

            # Website, when deployed, precedes staging navigation in every locale.
            # The per-branch build date is independent of the latest changed data.
            with patch("build.WEBSITE_URL", "https://example.invalid"):
                build_readmes(root, programs, countries, warnings, load_platform_docs(root),
                              staging_date="2027-01-10")
                for code in [*initial_langs, lang]:
                    page = root / "README.md" if code == "en" else root / "locales" / code / "README.md"
                    content = page.read_text()
                    index = f"/sync/platforms/directory/self-hosted/{code}/README.md"
                    self.assertLess(content.index("https://example.invalid"), content.index(index))
                    self.assertIn("2027-01-10", content)
            build_readmes(root, programs, countries, warnings, load_platform_docs(root))
            self.assertNotIn("2027-01-10", (root / "README.md").read_text())

            # Test exact locale code selection and all export formats using the real CLI.
            with patch("builtins.input", side_effect=["1", "all", lang, "2"]):
                cfg = export.run_wizard(programs, countries, export.Config(root=root))
            self.assertEqual(cfg.lang, lang)
            out = root / "dist"
            smoke_exports(root, out)
            with sqlite3.connect(out / "vdp-atlas.sqlite") as conn:
                row = conn.execute(
                    f'SELECT "notes_{lang}", "restriction_{lang}" FROM programs WHERE id=?',
                    (entry["id"],),
                ).fetchone()
                self.assertEqual(row, ("Nota de teste", "Restrição de teste"))
                row = conn.execute(f'SELECT "name_{lang}" FROM countries WHERE country_code=?', (cc,)).fetchone()
                self.assertEqual(row, ("País de teste",))
                self.assertEqual(conn.execute(f'SELECT "summary_{lang}" FROM do_not_test WHERE id=?',
                                              (dnt["id"],)).fetchone(), ("Resumo de teste",))
            single = read(out / f"vdp-atlas.{lang}.json")
            self.assertEqual(next(p["notes"] for p in single["programs"] if p["id"] == entry["id"]), "Nota de teste")
            fallback = next(p for p in programs if p["id"] != entry["id"] and p["notes"]["en"])
            self.assertEqual(fallback["notes"][lang], fallback["notes"]["en"])

            shutil.rmtree(locale)
            programs, countries, warnings = load_hydrated_dataset(root)
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                build_directory(root, programs, countries, warnings)
            build_readmes(root, programs, countries, warnings, load_platform_docs(root))
            self.assertIn(f"directory/self-hosted/{lang}", stderr.getvalue())
            self.assertIn(f"directory/do-not-test-{lang}.md", stderr.getvalue())
            self.assertNotIn("Teste de idioma", (root / "README.md").read_text())
            self.assertEqual(i18n.list_locales(root), initial_langs)


if __name__ == "__main__":
    unittest.main()
