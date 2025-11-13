from abc import ABC, abstractmethod

class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = montant

    @abstractmethod
    def payer(self) -> str:
        pass

class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        self._numero = numero
        self._cvv = cvv
        if not self._valider_numero():
            raise ValueError("Numéro de carte invalide.")

    def _valider_numero(self) -> bool:
        digits = [int(d) for d in self._numero if d.isdigit()]
        if len(digits) < 13 or len(digits) > 19:
            return False
        total = 0
        reverse = digits[::-1]
        for i, d in enumerate(reverse):
            if i % 2 == 1:
                d *= 2
                if d > 9:
                    d -= 9
            total += d
        return total % 10 == 0

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € effectué par Carte Bancaire (****{self._numero[-4:]})."

class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € effectué via PayPal ({self._email})."

class Crypto(Paiement):
    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        self._wallet_id = wallet_id
        self._reseau = reseau.upper()

    def payer(self) -> str:
        return f"Paiement de {self._montant:.6f} {self._reseau} envoyé depuis le wallet {self._wallet_id}."

def traiter_paiements(liste_paiements):
    for paiement in liste_paiements:
        print(paiement.payer())

if __name__ == "__main__":
    paiements = [
        CarteBancaire(120.50, "4539578763621486", "123"),
        CarteBancaire(75.90, "4485275742308327", "987"),
        PayPal(49.99, "client@example.com", "TOKEN1234"),
        PayPal(20.00, "test@paypal.com", "XYZ456"),
        Crypto(0.005, "0xABC12345DEF", "ETH"),
        Crypto(0.00034, "bc1qxyz123abc", "BTC"),
    ]
    traiter_paiements(paiements)
