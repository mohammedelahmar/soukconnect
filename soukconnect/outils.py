"""Fonctions utilitaires partagées par tout le projet."""

from decimal import ROUND_HALF_UP, Decimal

CENTIME = Decimal("0.01")


def arrondir(montant: Decimal) -> Decimal:
    """Arrondit un montant au centime, à la manière d'une caisse."""
    return montant.quantize(CENTIME, rounding=ROUND_HALF_UP)


def formater_prix(montant: Decimal) -> str:
    """Affiche un montant en dirhams."""
    texte = f"{arrondir(montant):,.2f}"
    texte = texte.replace(",", " ").replace(".", ",")
    return f"{texte} DH"
