import pytest

icones = pytest.importorskip("icones")  # ignoré si tkinter n'est pas installé


@pytest.mark.parametrize("note, attendu", [
    (0, 0), (1.2, 1), (3.0, 2), (5.0, 3), (7.0, 4), (9.9, 5), (10, 5), (-1, 0), (12, 5),
])
def test_nombre_etoiles(note, attendu):
    assert icones.nombre_etoiles(note) == attendu


def test_motifs_ont_des_lignes_de_meme_largeur():
    for nom, motif in icones.MOTIFS.items():
        assert len({len(ligne) for ligne in motif}) == 1, nom


