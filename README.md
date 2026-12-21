# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.

Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Réalisation individuelle

| **Nom** | **Compte GitHub** | **Rôle** |
|---|---|---|
| Mohammed Elahmar | @mohammedelahmar | Réalisation individuelle |

## Installer le projet

Cloner le dépôt :

```bash
git clone https://github.com/mohammedelahmar/soukconnect.git
cd soukconnect
```

Créer et activer l'environnement virtuel :

**Windows (PowerShell) :**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS :**

```bash
python -m venv .venv
source .venv/bin/activate
```

Installer les dépendances :

```bash
python -m pip install -r requirements.txt
```

## Structure du dépôt

```text
soukconnect/
    code de l'application (paquet Python)

tests/
    tests automatisés (pytest)

web/
    pages web (ateliers A1 à A3, interface du TP8)

docs/
    conception, mesures et documentation

mesures/
    scripts de mesure de performance (TP4, TP5)

IA.md
    journal d'utilisation de l'IA

requirements.txt
    dépendances du projet

README.md
    présentation et documentation du dépôt
```

## Avancement

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [x] TP5 · Arbres et complexité
- [ ] TP6 · Tests et qualité
- [ ] TP7 · Travail collaboratif
- [ ] TP8 · API web et volet IA