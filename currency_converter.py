import requests
from langchain_core.tools import tool


@tool
def currency_converter(amount: float, from_currency: str, to_currency: str) -> str:
    """
    Convert an amount from one currency to another using the latest exchange rate.

    Example:
    amount=100, from_currency="MYR", to_currency="USD"
    """

    try:
        from_currency = from_currency.upper()
        to_currency = to_currency.upper()

        url = f"https://api.frankfurter.app/latest?amount={amount}&from={from_currency}&to={to_currency}"

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        converted_amount = data["rates"][to_currency]

        return (
            f"{amount:.2f} {from_currency} = "
            f"{converted_amount:.2f} {to_currency}"
        )

    except Exception as e:
        return f"Currency conversion error: {e}"