from enum import StrEnum


class DonationStatus(StrEnum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    PAID = "paid"


class CurrencyType(StrEnum):
    UAH = "UAH"
    USD = "USD"
    EUR = "EUR"
