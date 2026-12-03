"""Connecteur du corpus de textes gratuits : lecture du manifeste, rangs stables par année."""

from pathlib import Path

from reperes_cote_ivoire import jo_corpus


def test_manifeste_textes_valide():
    textes = jo_corpus.charger_textes()
    assert len(textes) >= 30
    assert all(t["url_pdf"].startswith("https://") for t in textes)


def test_candidats_rangs_consecutifs():
    for annee, liste in jo_corpus.textes_par_annee().items():
        cands = jo_corpus.candidats(None, annee)
        assert [n for n, _ in cands] == list(range(1, len(liste) + 1))
    assert jo_corpus.candidats(None, 1950) == []


def test_annee_lue_dans_date(tmp_path: Path):
    f = tmp_path / "t.yml"
    f.write_text(
        "textes:\n"
        "  - {id: a, date: '2019-12-18', url_pdf: 'https://x/a.pdf'}\n"
        "  - {id: b, date: '2019', annee: 2020, url_pdf: 'https://x/b.pdf'}\n",
        encoding="utf-8",
    )
    par_annee = jo_corpus.textes_par_annee(f)
    assert [t["id"] for t in par_annee[2019]] == ["a"]
    assert [t["id"] for t in par_annee[2020]] == ["b"]
