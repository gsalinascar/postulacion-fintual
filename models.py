from const import StockSymbol

class Stock:
    '''
    Stocks defined as a separate entity. Each stock has a symbol and a current price.
    We define the getters for both attributes and a setter for the current price. (for recieving the last available price)
    '''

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
            raise ValueError("Stock price cannot be negative")
        self._current_price = value

    def __str__(self) -> str:
        return f"{self._symbol.name} - ${self._current_price}"


class StockMarket:
    '''
    StockMarket defined as a Singleton (there is only one market). It also work as a Factory for the stocks as we
    provide the initial data for the stocks. We define some methods for getting all stocks, one particular stock and updating the price.
    '''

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

    def get_stock(self, symbol: StockSymbol) -> Stock:
        '''
        Gets an existing stock from the market.
        '''
        stock = self._stocks.get(symbol, None)
        if stock is None:
            raise KeyError(f"Stock {symbol.name} not found in market")
        return stock

    def update_stock_price(self, symbol: StockSymbol, current_price: float) -> None:
        '''
        Updates the price of an existing stock in the market.
        '''
        stock = self.get_stock(symbol)
        try:
            stock.current_price = current_price
        except KeyError as e:
            raise e

    def add_stock(self, symbol: StockSymbol, current_price: float) -> None:
        '''
        Adds a new stock to the market based on the given symbol and price.
        '''
        if symbol in self._stocks.keys():
            raise ValueError(f"Stock {symbol.name} already exists in market")
        self._stocks[symbol] = Stock(symbol, current_price)    


class Portfolio:
    def __init__(self, initial_stock_holding: dict[StockSymbol, float], market: StockMarket, base_allocation: dict[StockSymbol, float]):
        self._stock_holdings: dict[StockSymbol, float] = initial_stock_holding
        self._market: StockMarket = market
        self._allocation: dict[StockSymbol, float] = base_allocation

    def add_stock(self, symbol: StockSymbol, quantity: int) -> None:
        '''
        Adds a quantity of a stock to the portfolio. It has to be already in the market.
        '''
        if symbol not in self._market.stocks:
            raise KeyError(f"Stock {symbol.name} not found in market")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        if symbol in self._stock_holdings.keys():
            self._stock_holdings[symbol] += quantity
        else:
            self._stock_holdings[symbol] = quantity

    def remove_stock(self, symbol: StockSymbol, quantity: int) -> None:
        '''
        Removes a quantity of a stock from the portfolio. It has to be already in the portfolio.
        '''
        if symbol not in self._stock_holdings.keys():
            raise KeyError(f"Stock {symbol.name} not found in portfolio")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        if self._stock_holdings[symbol] < quantity:
            raise ValueError(f"Stock {symbol.name} has only {self._stock_holdings[symbol]} units in portfolio")

        self._stock_holdings[symbol] -= quantity

    def _get_stock_current_value(self, symbol: StockSymbol) -> float:
        '''
        Gets the current value of a stock in the portfolio.
        '''
        return self._market.get_stock(symbol).current_price

    def get_total_value(self) -> float:
        '''
        Calculates the total value of the portfolio.
        '''
        total_value = 0
        for stock, quantity in self._stock_holdings.items():
            total_value += self._get_stock_current_value(stock) * quantity
        return total_value

    def _calulate_stock_adjustment(self, objective: float, current: float, stock: StockSymbol) -> float:
        '''
        Calculates how much of a stock should be bought/sold based on desired and current holdings.
        '''
        return (objective - current) / self._get_stock_current_value(stock)

    def rebalance(self) -> dict[StockSymbol, dict[str, float]]:
        '''
        Calculates how much of a stock should be bought/sold to achieve the desired allocation.
        Returns a dict with the actions required by stock
        '''
        actions: dict[StockSymbol, dict[str, float]] = {}

        total_portfolio_value = self.get_total_value()
        for stock, quantity in self._stock_holdings.items():
            holding_objective_value = total_portfolio_value * self._allocation[stock]
            holding_current_value = self._get_stock_current_value(stock) * quantity

            if holding_objective_value > holding_current_value:
                actions[stock.name] = {
                    "action": "buy",
                    "quantity": self._calulate_stock_adjustment(holding_objective_value, holding_current_value, stock)
                }
            elif holding_objective_value < holding_current_value:
                actions[stock.name] = {
                    "action": "sell",
                    "quantity": self._calulate_stock_adjustment(holding_current_value, holding_objective_value, stock)
                }

        return actions

    def __str__(self) -> str:
        output = "Portfolio composition:\n"
        for stock, quantity in self._stock_holdings.items():
            output += f"\t{quantity} {stock.name} - ${self._get_stock_current_value(stock)} c/u\n"
        output += f"\tTotal value: {self.get_total_value()}"
        return output
