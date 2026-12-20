import pytest

from soukconnect.client import Client


def test_un_client_valide():
    youssef = Client("Youssef Alaoui", "Youssef@Example.ma", "Casablanca")

    assert youssef.email == "youssef@example.ma"
    assert youssef.nom == "Youssef Alaoui"
    assert youssef.ville == "Casablanca"
    assert not youssef.est_pro()


@pytest.mark.parametrize(
    "email",
    ["youssef", "youssef@", "@example.ma", "y ou@ex.ma"],
)
def test_un_email_invalide_est_refuse(email):
    with pytest.raises(ValueError):
        Client("Youssef", email, "Casablanca")


def test_deux_clients_de_meme_email_sont_egaux():
    client1 = Client("Y. A.", "y@ex.ma", "Rabat")
    client2 = Client("Youssef", "Y@EX.MA", "Fès")

    assert client1 == client2
    assert hash(client1) == hash(client2)


def test_client_professionnel():
    client = Client("Fatima", "fatima@example.ma", "Essaouira", est_pro=True)

    assert client.est_pro()
