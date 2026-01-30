from models import StockMarket, Stock, Portfolio
import pytest
from const import StockSymbol

@pytest.fixture
def clean_singleton():
    yield
    StockMarket._instance = None

@pytest.fixture
def stock():
    return Stock(StockSymbol.AAPL, 100)

@pytest.fixture
def portfolio():
    initial_stock_holding = {StockSymbol.AAPL: 10, StockSymbol.GOOGL: 20, StockSymbol.MSFT: 30}
    market = StockMarket()
    market.add_stock(StockSymbol.AAPL, 150)
    market.add_stock(StockSymbol.GOOGL, 280)
    market.add_stock(StockSymbol.MSFT, 220)
    base_allocation = {StockSymbol.AAPL: 0.3, StockSymbol.GOOGL: 0.4, StockSymbol.MSFT: 0.3}

    yield Portfolio(initial_stock_holding, market, base_allocation)
    StockMarket._instance = None


class TestStock:
    def test_stock_symbol_property(self, stock: Stock):
        assert stock.symbol == StockSymbol.AAPL

    def test_stock_symbol_setter_not_allowed(self, stock: Stock):
        with pytest.raises(AttributeError, match="property 'symbol' of 'Stock' object has no setter"):
            stock.symbol = StockSymbol.GOOGL

    def test_stock_current_price_property(self, stock: Stock):
        assert stock.current_price == 100

    def test_stock_current_price_setter(self, stock: Stock):
        stock.current_price = 200
        assert stock.current_price == 200

    def test_stock_current_price_setter_negative(self, stock: Stock):
        with pytest.raises(ValueError, match="Stock price cannot be negative"):
            stock.current_price = -1


class TestStockMarket:
    def test_stockmarket_is_singleton(self, clean_singleton):
        market_1 = StockMarket()
        market_2 = StockMarket()
        assert market_1 is market_2

    def test_stockmarket_shares_state(self, clean_singleton):
       market_1 = StockMarket()
       market_2 = StockMarket()
       market_1.add_stock(StockSymbol.AAPL, 100)
       assert market_1.get_stock(StockSymbol.AAPL) is market_2.get_stock(StockSymbol.AAPL)

    def test_stockmarket_add_stock(self, clean_singleton):
        market = StockMarket()
        assert len(market.stocks) == 0
        market.add_stock(StockSymbol.AAPL, 100)
        assert len(market.stocks) == 1

    def test_stockmarket_add_stock_duplicate(self, clean_singleton):
        market = StockMarket()
        market.add_stock(StockSymbol.AAPL, 100)
        with pytest.raises(ValueError, match="Stock AAPL already exists in market"):
            market.add_stock(StockSymbol.AAPL, 100)

    def test_stockmarket_get_stock(self, clean_singleton):
        expected_stock = Stock(StockSymbol.AAPL, 100)

        market = StockMarket()
        market.add_stock(StockSymbol.AAPL, 100)
        actual_stock = market.get_stock(StockSymbol.AAPL)

        assert (
            actual_stock.symbol == expected_stock.symbol and
            actual_stock.current_price == expected_stock.current_price
        )

    def test_stockmarket_get_stock_not_found(self, clean_singleton):
        market = StockMarket()
        with pytest.raises(KeyError, match="Stock AAPL not found in market"):
            market.get_stock(StockSymbol.AAPL)

    def test_stockmarket_update_stock_price(self, clean_singleton):
        market = StockMarket()
        market.add_stock(StockSymbol.AAPL, 100)
        market.update_stock_price(StockSymbol.AAPL, 200)
        assert market.get_stock(StockSymbol.AAPL).current_price == 200

    def test_stockmarket_update_stock_price_not_found(self, clean_singleton):
        market = StockMarket()
        with pytest.raises(KeyError, match="Stock AAPL not found in market"):
            market.update_stock_price(StockSymbol.AAPL, 200)


class TestPortfolio:
    def test_portfolio_add_stock(self, clean_singleton):
        initial_stock_holding = {StockSymbol.AAPL: 10, StockSymbol.GOOGL: 20}
        market = StockMarket()
        market.add_stock(StockSymbol.AAPL, 150)
        market.add_stock(StockSymbol.GOOGL, 280)
        market.add_stock(StockSymbol.MSFT, 220)
        base_allocation = {StockSymbol.AAPL: 0.3, StockSymbol.GOOGL: 0.4, StockSymbol.MSFT: 0.3}

        portfolio = Portfolio(initial_stock_holding, market, base_allocation)

        portfolio.add_stock(StockSymbol.MSFT, 100)
        assert portfolio._stock_holdings[StockSymbol.MSFT] == 100

    def test_portfolio_add_existing_stock(self, portfolio: Portfolio):
        portfolio.add_stock(StockSymbol.AAPL, 10)
        assert portfolio._stock_holdings[StockSymbol.AAPL] == 20

    def test_portfolio_add_stock_negative_quantity(self, portfolio: Portfolio):
        with pytest.raises(ValueError, match="Quantity cannot be negative"):
            portfolio.add_stock(StockSymbol.AAPL, -1)

    def test_portfolio_add_stock_not_found(self, portfolio: Portfolio):
        with pytest.raises(KeyError, match="Stock AMZN not found in market"):
            portfolio.add_stock(StockSymbol.AMZN, 100)

    def test_portfolio_remove_stock(self, portfolio: Portfolio):
        portfolio.remove_stock(StockSymbol.AAPL, 10)
        assert portfolio._stock_holdings[StockSymbol.AAPL] == 0

    def test_portfolio_remove_stock_negative_quantity(self, portfolio: Portfolio):
        with pytest.raises(ValueError, match="Quantity cannot be negative"):
            portfolio.remove_stock(StockSymbol.AAPL, -1)

    def test_portfolio_remove_stock_not_found(self, portfolio: Portfolio):
        with pytest.raises(KeyError, match="Stock AMZN not found in portfolio"):
            portfolio.remove_stock(StockSymbol.AMZN, 100)

    def test_portfolio_remove_stock_not_enough(self, portfolio: Portfolio):
        with pytest.raises(ValueError, match="Stock AAPL has only 10 units in portfolio"):
            portfolio.remove_stock(StockSymbol.AAPL, 11)

    def test_portfolio_get_total_value(self, portfolio: Portfolio):
        assert portfolio.get_total_value() == 10 * 150 + 20 * 280 + 30 * 220

    def test_portfolio_rebalance(self, portfolio: Portfolio):
        assert portfolio.rebalance() == {
            StockSymbol.AAPL.name: {
                "action": "buy",
                "quantity": 17.4
            },
            StockSymbol.GOOGL.name: {
                "action": "sell",
                "quantity": 0.42857142857142855
            },
            StockSymbol.MSFT.name: {
                "action": "sell",
                "quantity": 11.318181818181818
            }
        }