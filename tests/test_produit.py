from decimal import Decimal

import pytest

from soukconnect.cooperative import Cooperative
from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.produit import ProduitEnStock


@pytest.fixture
def cooperative():
    return Cooperative("Coopérative Mogador", "Essaouira")


@pytest.fixture
def produit(cooperative):
    return ProduitEnStock("ARG-250", "Huile d'argan", Decimal("149.90"), 20, cooperative)


def test_creer_un_produit(produit):
    assert produit.sku == "ARG-250"
    assert produit.nom == "Huile d'argan"
    assert produit.prix == Decimal("149.90")
    assert produit.stock == 20


def test_sku_invalide(cooperative):
    with pytest.raises(ValueError):
        ProduitEnStock("abc-123", "Huile", Decimal("10"), 5, cooperative)


def test_nom_obligatoire(cooperative):
    with pytest.raises(ValueError):
        ProduitEnStock("ARG-250", " ", Decimal("10"), 5, cooperative)


def test_prix_doit_etre_decimal(cooperative):
    with pytest.raises(TypeError):
        ProduitEnStock("ARG-250", "Huile", 149.90, 5, cooperative)


def test_prix_doit_etre_positif(cooperative):
    with pytest.raises(ValueError):
        ProduitEnStock("ARG-250", "Huile", Decimal("0"), 5, cooperative)


def test_prix_est_arrondi(cooperative):
    produit = ProduitEnStock("ARG-250", "Huile", Decimal("149.995"), 5, cooperative)
    assert produit.prix == Decimal("150.00")


def test_stock_initial_ne_peut_pas_etre_negatif(cooperative):
    with pytest.raises(ValueError):
        ProduitEnStock("ARG-250", "Huile", Decimal("10"), -1, cooperative)


def test_reserver_reduit_le_stock(produit):
    produit.reserver(3)
    assert produit.stock == 17


def test_reserver_plus_que_le_stock_est_refuse(produit):
    with pytest.raises(StockInsuffisant):
        produit.reserver(25)

    assert produit.stock == 20


def test_liberer_augmente_le_stock(produit):
    produit.reserver(3)
    produit.liberer(3)
    assert produit.stock == 20


def test_reapprovisionner_augmente_le_stock(produit):
    produit.reapprovisionner(10)
    assert produit.stock == 30


@pytest.mark.parametrize("quantite", [0, -1, True, 1.5])
def test_quantite_invalide_est_refusee(produit, quantite):
    with pytest.raises(QuantiteInvalide):
        produit.reserver(quantite)


def test_deux_produits_de_meme_sku_sont_egaux(cooperative):
    p1 = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 5, cooperative)
    p2 = ProduitEnStock("ARG-250", "Autre huile", Decimal("150"), 10, cooperative)

    assert p1 == p2
    assert hash(p1) == hash(p2)


def test_stock_est_en_lecture_seule(produit):
    with pytest.raises(AttributeError):
        produit.stock = -5
