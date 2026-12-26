import unittest
from tradejournallite import summarize

def row(i,side="long",entry="100",exit="110",fees="5"):
    return dict(trade_id=i,symbol="DEMO",side=side,quantity="10",entry=entry,exit=exit,fees=fees)

class JournalTests(unittest.TestCase):
    def test_long(self):
        self.assertEqual(summarize([row("1")])["net_pnl"],"95")
    def test_short_and_drawdown(self):
        r=summarize([row("1"),row("2","short",exit="120")])
        self.assertEqual(r["net_pnl"],"-110")
        self.assertEqual(r["max_realized_drawdown"],"205")
        self.assertEqual(r["win_rate_pct"],"50.00")
    def test_duplicate(self):
        with self.assertRaises(ValueError): summarize([row("1"),row("1")])
    def test_empty(self):
        self.assertEqual(summarize([])["win_rate_pct"],"0.00")
    def test_invalid(self):
        with self.assertRaises(ValueError): summarize([row("1",fees="-1")])
