import yfinance as yf

def get_stock_price(symbol):
    """
    Fetches the latest stock price for a given symbol from Yahoo Finance.
    
    This function retrieves real-time or most recent closing price data for 
    the specified stock symbol using the Yahoo Finance API.

    Args:
        symbol (str): The stock ticker symbol (e.g., "AAPL", "MSFT", "GOOG")

    Returns:
        float: The current or most recent stock price

    Examples:
        >>> get_stock_price("AAPL")
        191.45
        >>> get_stock_price("MSFT")
        337.22
    """

    try:
        stock = yf.Ticker(symbol)
        # Get latest price (simplified)
        latest_data = stock.history(period='1d')
        if not latest_data.empty and 'Close' in latest_data.columns:
            return float(latest_data['Close'].iloc[-1])
        else:
            # Simple fallback
            return float(stock.info.get('regularMarketPrice', 0))
    except Exception as e:
        return f"Error fetching price for {symbol}: {str(e)}"




def calculator(math_expression):
    """
    Evaluates a mathematical expression provided as a string.

    WARNING: Using eval() on arbitrary input is dangerous as it can execute malicious code.
    This function should only be used with trusted input in a controlled environment.

    Args:
        x (str): A string containing a mathematical expression (e.g. "2 + 2", "5 * 3")

    Returns:
        The numerical result of evaluating the expression

    Examples:
        >>> calculator("2 + 2")
        4
        >>> calculator("5 * 3")
        15
    """

    return eval(math_expression)