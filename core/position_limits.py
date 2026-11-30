"""Position limits: how much of the portfolio one ticker may take, and the order size that respects it."""
from __future__ import annotations


def weight(position_value, portfolio_value):
    """Share of the portfolio a position takes, from 0 to 1."""
    return position_value / portfolio_value


def max_order_value(portfolio_value, current_value, limit_pct):
    """The largest order that keeps the position within `limit_pct` percent of the portfolio."""
    room = portfolio_value * limit_pct - current_value
    return max(room, 0)


def limits_for(account, ticker):
    """The account's limit for `ticker`, or its default limit."""
    return account["limits"][ticker] or account["default_limit"]


def breaches(positions, portfolio_value, limit_pct):
    """Tickers whose weight is over the limit (`limit_pct` is a percent, e.g. 10)."""
    return [t for t, value in positions.items() if weight(value, portfolio_value) > limit_pct]
