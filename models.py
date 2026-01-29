from const import StockSymbol

class Stock:

    def __init__(self, symbol: StockSymbol, current_price: float):
        self._symbol = symbol
        self._current_price = current_price

    @property
    def symbol(self) -> StockSymbol:
        return self._symbol

    @property
    def current_price(self) -> float:
        return self._current_price

    @current_price.setter
    def current_price(self, value: float) -> None:
        if value < 0:
            raise ValueError("El precio del stock no puede ser negativo")
        self._current_price = value

    def __str__(self) -> str:
        return f"{self._symbol.name} - ${self._current_price}"


class StockMarket:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, '_initialized'):
            self._stocks: dict[StockSymbol, Stock] = {}
            self._initialized = True

    @property
    def stocks(self) -> list[StockSymbol]:
        return list(self._stocks.keys())

    def add_stock(self, symbol: StockSymbol, current_price: float) -> None:
        self._stocks[symbol] = Stock(symbol, current_price)

    def get_stock(self, symbol: StockSymbol):
        return self._stocks[symbol]
