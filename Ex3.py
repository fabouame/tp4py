from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = montant

    @abstractmethod
    def payer(self):
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        self.__numero = numero
        self.__cvv = cvv

    def _verifier_luhn(self):
        digits = [int(d) for d in str(self.__numero)]
        for i in range(len(digits) - 2, -1, -2):
            d = digits[i] * 2
            digits[i] = d - 9 if d > 9 else d
        return sum(digits) % 10 == 0

    def payer(self):
        if not self._verifier_luhn():
            return f"Échec du paiement par carte (numéro invalide)."
        return f"Paiement de {self._montant:.2f}€ effectué par Carte Bancaire."


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        self.__email = email
        self.__token = token

    def payer(self):
        if "@" not in self.__email:
            return "Échec du paiement PayPal (email invalide)."
        return f"Paiement de {self._montant:.2f}€ effectué via PayPal ({self.__email})."


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self.__wallet_id = wallet_id
        self.__reseau = reseau.upper()

    def payer(self):
        if self.__reseau not in ("BTC", "ETH", "SOL"):
            return f"Réseau {self.__reseau} non supporté."
        return f"Paiement de {self._montant:.2f}€ effectué en crypto ({self.__reseau})."


def traiter_paiements(liste):
    for p in liste:
        print(p.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(120.50, "4539682995824395", "123"),
        CarteBancaire(89.99, "4539682995824394", "321"),
        PayPal(45.00, "client@mail.com", "tok123"),
        PayPal(75.25, "adresse_invalide", "tok999"),
        Crypto(250.0, "0xabc123", "ETH"),
        Crypto(100.0, "0xbtc987", "XRP")
    ]

    traiter_paiements(paiements)
