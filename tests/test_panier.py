from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock


@pytest.fixture
def client():
    return Client("Youssef", "youssef@example.ma", "Casablanca")


@pytest.fixture
def produit():
    return ProduitEnStock("ARG-250", "Huile d'argan", Decimal("149.90"), 10)


@pytest.fixture
def panier(client):
    return Panier(client)


def test_creer_un_panier_vide(panier, client):
    assert panier.client == client
    assert panier.est_vide()
    assert panier.nombre_articles() == 0


def test_ajouter_un_produit(panier, produit):
    panier.ajouter(produit, 2)

    assert panier.quantite_de(produit) == 2
    assert panier.nombre_articles() == 2
    assert not panier.est_vide()


def test_ajouter_le_meme_produit_cumule_les_quantites(panier, produit):
    panier.ajouter(produit, 2)
    panier.ajouter(produit, 3)

    assert panier.quantite_de(produit) == 5


def test_ajouter_plus_que_le_stock_est_refuse(panier, produit):
    with pytest.raises(StockInsuffisant):
        panier.ajouter(produit, 11)

    assert panier.est_vide()
    assert produit.stock == 10


def test_quantite_invalide_est_refusee(panier, produit):
    with pytest.raises(QuantiteInvalide):
        panier.ajouter(produit, 0)


def test_retirer_une_partie_de_la_quantite(panier, produit):
    panier.ajouter(produit, 5)
    panier.retirer(produit, 2)

    assert panier.quantite_de(produit) == 3


def test_retirer_toute_la_ligne(panier, produit):
    panier.ajouter(produit, 3)
    panier.retirer(produit)

    assert panier.est_vide()


def test_retirer_une_quantite_superieure_supprime_la_ligne(panier, produit):
    panier.ajouter(produit, 2)
    panier.retirer(produit, 5)

    assert panier.est_vide()


def test_changer_quantite(panier, produit):
    panier.ajouter(produit, 2)
    panier.changer_quantite(produit, 6)

    assert panier.quantite_de(produit) == 6


def test_sous_total_et_vider(panier, produit):
    panier.ajouter(produit, 2)

    assert panier.sous_total() == Decimal("299.80")

    panier.vider()

    assert panier.est_vide()
    assert panier.sous_total() == Decimal("0")
