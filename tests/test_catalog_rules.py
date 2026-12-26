import unittest

from catalog_rules import (
    ALLOWED_CATEGORIES,
    CATEGORY_ORDER,
    is_adult_name,
    is_nsfw,
    normalize_tv_types,
)


class CatalogRuleTests(unittest.TestCase):
    def test_category_contract_has_exact_ten_values(self):
        self.assertEqual(CATEGORY_ORDER, [
            "Movie", "Series", "Anime", "Cartoon", "Asian Drama",
            "Livestream", "Documentary", "Torrent", "Audio", "Others",
        ])
        self.assertEqual(ALLOWED_CATEGORIES, set(CATEGORY_ORDER))

    def test_sports_and_live_tv_are_livestream(self):
        for value in ("Sports", "sport", "Live", "TV Live", "TV Channel", "Television"):
            with self.subTest(value=value):
                categories, _, unknown, review = normalize_tv_types([value])
                self.assertEqual(categories, ["Livestream"])
                self.assertFalse(unknown)
                self.assertFalse(review)

    def test_known_categories_map_to_cloudstream_contract(self):
        cases = {
            "Movie": "Movie", "TvSeries": "Series", "AnimeMovie": "Anime",
            "Cartoon": "Cartoon", "AsianDrama": "Asian Drama",
            "Documentaries": "Documentary", "Torrent": "Torrent",
            "Music": "Audio", "Others": "Others",
        }
        for source, expected in cases.items():
            with self.subTest(source=source):
                self.assertEqual(normalize_tv_types([source])[0], [expected])

    def test_unknown_types_fall_back_to_others_and_need_review(self):
        categories, original, unknown, review = normalize_tv_types(["ExperimentalMedia"])
        self.assertEqual(categories, ["Others"])
        self.assertEqual(original, ["ExperimentalMedia"])
        self.assertEqual(unknown, ["ExperimentalMedia"])
        self.assertTrue(review)

    def test_missing_types_fall_back_to_others_and_need_review(self):
        self.assertEqual(normalize_tv_types(None), (["Others"], [], [], True))

    def test_explicit_override_is_validated(self):
        self.assertEqual(
            normalize_tv_types(["Sports"], ["Livestream", "Others"])[0],
            ["Livestream", "Others"],
        )
        with self.assertRaises(ValueError):
            normalize_tv_types(["Movie"], ["Lainnya"])

    def test_adult_names_and_provider_filenames_are_detected(self):
        self.assertTrue(is_adult_name("JavGuruProvider"))
        self.assertTrue(is_adult_name("SafeProvider", "MissAVProvider"))
        self.assertTrue(is_nsfw({
            "name": "Safe Display Name",
            "internalName": "SafeInternal",
            "url": "https://example.test/builds/Nekopoi.cs3",
        }))

    def test_java_provider_is_not_false_positive_for_jav(self):
        self.assertFalse(is_adult_name("JavaProvider"))
        self.assertFalse(is_adult_name("JavaScriptExtractor"))
        self.assertFalse(is_nsfw({
            "name": "Java Stream Provider",
            "internalName": "JavaProvider",
            "url": "https://example.test/builds/JavaProvider.cs3",
        }))


if __name__ == "__main__":
    unittest.main()


class WorkflowSyntaxTests(unittest.TestCase):
    def test_all_embedded_python_heredocs_compile(self):
        from pathlib import Path
        import textwrap

        workflow = Path(".github/workflows/audit-plugin-urls.yml").read_text(encoding="utf-8")
        lines = workflow.splitlines()
        checked = 0
        index = 0
        while index < len(lines):
            if lines[index].strip() in {"python3 <<'PY'", "python <<'PY'"}:
                index += 1
                block = []
                while index < len(lines) and lines[index].strip() != "PY":
                    block.append(lines[index])
                    index += 1
                self.assertLess(index, len(lines), "Python heredoc tidak ditutup")
                source = textwrap.dedent("\\n".join(block))
                compile(source, f"audit-plugin-urls.yml:block-{checked + 1}", "exec")
                checked += 1
            index += 1
        self.assertGreater(checked, 0, "Tidak ada blok Python yang diperiksa")
