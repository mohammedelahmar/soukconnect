from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.commande import Commande, StatutCommande
from soukconnect.exceptions import PanierVide, StockInsuffisant, TransitionInterdite
from soukconnect.panier import Panier
from soukconnect.produit import Produit


@pytest.fixture
def client():
    return Client("Youssef", "youssef@example.ma", "Casablanca")


@pytest.fixture
def produit():
    return Produit("ARG-250", "Huile d'argan", Decimal("149.90"), 20)


@pytest.fixture
def panier(client, produit):
    panier = Panier(client)
    panier.ajouter(produit, 2)
    return panier


def test_creer_commande_depuis_panier(panier, produit, client):
    commande = Commande.depuis_panier(panier)

    assert commande.client == client
    assert commande.statut == StatutCommande.EN_ATTENTE
    assert commande.numero.startswith("SC-")
    assert commande.lignes[0].quantite == 2
    assert panier.est_vide()
    assert produit.stock == 18


def test_commander_un_panier_vide_est_refuse(client):
    panier = Panier(client)

    with pytest.raises(PanierVide):
        Commande.depuis_panier(panier)


def test_calculer_sous_total(produit, panier):
    commande = Commande.depuis_panier(panier)

    assert commande.sous_total() == Decimal("299.80")


def test_frais_de_livraison(produit, panier):
    commande = Commande.depuis_panier(panier)

    assert commande.frais_livraison() == Decimal("35")
    assert commande.total() == Decimal("334.80")


def test_livraison_gratuite_si_superieur_a_500(client):
    produit = Produit("ARG-250", "Huile", Decimal("250"), 10)
    panier = Panier(client)
    panier.ajouter(produit, 3)

    commande = Commande.depuis_panier(panier)

    assert commande.sous_total() == Decimal("750")
    assert commande.frais_livraison() == Decimal("0")
    assert commande.total() == Decimal("750")


def test_prix_est_fige_dans_la_commande(produit, panier):
    commande = Commande.depuis_panier(panier)

    produit.prix = Decimal("200")

    assert commande.lignes[0].prix_unitaire == Decimal("149.90")
    assert commande.sous_total() == Decimal("299.80")


def test_payer_commande(produit, panier):
    commande = Commande.depuis_panier(panier)

    commande.payer()

    assert commande.statut == StatutCommande.PAYEE


def test_cycle_de_vie_complet(produit, panier):
    commande = Commande.depuis_panier(panier)

    commande.payer()
    commande.expedier()
    commande.livrer()

    assert commande.statut == StatutCommande.LIVREE
    assert commande.historique == (
        StatutCommande.EN_ATTENTE,
        StatutCommande.PAYEE,
        StatutCommande.EXPEDIEE,
        StatutCommande.LIVREE,
    )


def test_transition_interdite(produit, panier):
    commande = Commande.depuis_panier(panier)

    with pytest.raises(TransitionInterdite):
        commande.expedier()


def test_annuler_commande_restitue_le_stock(produit, panier):
    commande = Commande.depuis_panier(panier)

    assert produit.stock == 18

    commande.annuler()

    assert commande.statut == StatutCommande.ANNULEE
    assert produit.stock == 20


def test_annuler_une_commande_deja_annulee_est_refuse(produit, panier):
    commande = Commande.depuis_panier(panier)

    commande.annuler()

    with pytest.raises(TransitionInterdite):
        commande.annuler()

    assert produit.stock == 20


def test_reservation_tout_ou_rien(client):
    p1 = Produit("ARG-250", "Huile", Decimal("100"), 10)
    p2 = Produit("ARG-310", "Amlou", Decimal("50"), 2)

    panier = Panier(client)
    panier.ajouter(p1, 3)
    panier.ajouter(p2, 2)

    # Le deuxième produit devient indisponible après son ajout au panier.
    p2.reserver(2)

    with pytest.raises(StockInsuffisant):
        Commande.depuis_panier(panier)

    # La première réservation a été annulée.
    assert p1.stock == 10

    # Le stock du deuxième produit reste dans son état précédent.
    assert p2.stock == 0

    # Le panier n'a pas été vidé.
    assert panier.nombre_articles() == 5
