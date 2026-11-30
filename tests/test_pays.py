"""Tests minimaux du spécifique pays."""

from reperes_cote_ivoire import pays


def test_constantes_pays():
    assert pays.CODE_EDEN == "C"
    assert pays.DEVISE == "FCFA"


def test_modele_openfisca_absent():
    # Pas de modèle voisin pour l'instant : le garde-fou conditionnel du socle doit le voir absent.
    from socle import openfisca_params as ofp

    assert ofp.modele_present(pays.MODELE_OPENFISCA) is False
