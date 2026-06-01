"""
Модуль с функциями-генераторами для эффективной обработки больших объемов данных транзакций.

Содержит генераторы для:
- фильтрации транзакций по валюте
- получения описаний транзакций
- генерации номеров банковских карт в заданном диапазоне
"""

from typing import Iterator, Dict, Any, List


def filter_by_currency(transactions: List[Dict[str, Any]], currency_code: str) -> Iterator[Dict[str, Any]]:
    """
    Возвращает итератор, который поочередно выдает транзакции с указанной валютой.

    Args:
        transactions: Список словарей с данными о транзакциях
        currency_code: Код валюты для фильтрации (например, "USD", "EUR", "RUB")

    Yields:
        Транзакции, где валюта операции соответствует заданной

    Examples:
        >>> transactions = [
        ...     {"id": 1, "operationAmount": {"currency": {"code": "USD"}}},
        ...     {"id": 2, "operationAmount": {"currency": {"code": "EUR"}}},
        ... ]
        >>> usd_transactions = filter_by_currency(transactions, "USD")
        >>> next(usd_transactions)
        {'id': 1, 'operationAmount': {'currency': {'code': 'USD'}}}
    """
    for transaction in transactions:
        # Безопасная проверка наличия всех необходимых ключей
        if isinstance(transaction, dict):
            operation_amount = transaction.get("operationAmount")
            if isinstance(operation_amount, dict):
                currency = operation_amount.get("currency")
                if isinstance(currency, dict) and currency.get("code") == currency_code:
                    yield transaction


def transaction_descriptions(transactions: List[Dict[str, Any]]) -> Iterator[str]:
    """
    Принимает список словарей с транзакциями и возвращает описание каждой операции по очереди.

    Args:
        transactions: Список словарей с данными о транзакциях

    Yields:
        Описание транзакции (строка)

    Examples:
        >>> transactions = [
        ...     {"description": "Перевод организации"},
        ...     {"description": "Перевод со счета на счет"},
        ... ]
        >>> descriptions = transaction_descriptions(transactions)
        >>> next(descriptions)
        'Перевод организации'
    """
    for transaction in transactions:
        if isinstance(transaction, dict) and "description" in transaction:
            yield transaction["description"]


def card_number_generator(start: int, stop: int) -> Iterator[str]:
    """
    Генерирует номера банковских карт в формате 'XXXX XXXX XXXX XXXX' в заданном диапазоне.

    Args:
        start: Начальное значение диапазона (от 1 до 9999 9999 9999 9999)
        stop: Конечное значение диапазона (до 9999 9999 9999 9999)

    Yields:
        Номер карты в отформатированном виде

    Examples:
        >>> for card_number in card_number_generator(1, 5):
        ...     print(card_number)
        0000 0000 0000 0001
        0000 0000 0000 0002
        0000 0000 0000 0003
        0000 0000 0000 0004
    """
    for number in range(start, stop + 1):
        # Форматируем число в 16-значный номер карты
        formatted_number = f"{number:016d}"
        # Добавляем пробелы после каждых 4 цифр
        card_number = " ".join(
            formatted_number[i : i + 4] for i in range(0, 16, 4)
        )
        yield card_number