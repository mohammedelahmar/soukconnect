from decimal import Decimal

import pytest

from soukconnect.cooperative import Cooperative
from soukconnect.produit import ProduitEnStock


def test_creer_une_cooperative():
    cooperative = Cooperative("  Mogador  ", "  Essaouira  ")

    assert cooperative.nom == "Mogador"
    assert cooperative.ville == "Essaouira"


def test_nom_vide_est_refuse():
    with pytest.raises(ValueError):
        Cooperative(" ", "Essaouira")


def test_publier_un_produit():
    cooperative = Cooperative("Mogador", "Essaouira")
    produit = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 10, cooperative)

    cooperative.publier(produit)

    assert produit in cooperative.produits


def test_refuser_produit_d_une_autre_cooperative():
    cooperative1 = Cooperative("Mogador", "Essaouira")
    cooperative2 = Cooperative("Safi", "Safi")
    produit = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 10, cooperative1)

    with pytest.raises(ValueError):
        cooperative2.publier(produit)


def test_refuser_un_sku_deja_publie():
    cooperative = Cooperative("Mogador", "Essaouira")
    p1 = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 10, cooperative)
    p2 = ProduitEnStock("ARG-250", "Autre huile", Decimal("120"), 5, cooperative)

    cooperative.publier(p1)

    with pytest.raises(ValueError):
        cooperative.publier(p2)


def test_calculer_valeur_du_stock():
    cooperative = Cooperative("Mogador", "Essaouira")

    p1 = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 10, cooperative)
    p2 = ProduitEnStock("ARG-310", "Amlou", Decimal("50"), 4, cooperative)

    cooperative.publier(p1)
    cooperative.publier(p2)

    assert cooperative.valeur_stock() == Decimal("1200")
