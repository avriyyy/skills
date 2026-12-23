"""Offline regression checks. All prices are synthetic. No chart or account writes."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "uniflow-vela" / "scripts"))
import market
import plan

PERP = market.resolve("BINANCE:TESTUSDT.P", "5M")
SPOT = market.resolve("TESTUSDT", "5M")


class Candles(unittest.TestCase):
    def setUp(self):
        self.rows = [[300*i, 100, 101, 99, 100, 5] for i in range(36)]
        self.now = self.rows[-1][0] + 35

    def test_resolution(self):
        self.assertEqual(market.resolve("testusdt.p", "5m"), PERP)
        self.assertEqual(PERP["vela_timeframe"], "5m")
        self.assertEqual(PERP["rawSymbol"], "TESTUSDT")
        self.assertEqual(SPOT["category"], "SPOT")
        self.assertEqual(market.resolve("TESTUSDT", "1M")["interval"], "1m")
        self.assertEqual(market.resolve("TESTUSDT", "1D")["vela_timeframe"], "1D")
        for pair, frame in [("COINBASE:BTCUSDT", "5m"), ("BTC.P.P", "4H"), ("BTCUSDT", "0M")]:
            with self.assertRaises(ValueError):
                market.resolve(pair, frame)

    def test_live_candle_excluded(self):
        self.rows[-1][1:] = [100, 500, 3, 450, 99999]
        result = market.summarize(self.rows, "5m", self.now)
        self.assertEqual(result["closed_count"], 35)
        self.assertEqual(result["range_low_high"], [99, 101])
        self.assertEqual(result["atr14"], 2)
        self.assertEqual(result["structure_last40"], [])
        self.assertEqual(result["volume_vs_prior20_median"], 1)

    def test_month_of_daily_fallback_includes_open_bar(self):
        rows = [[i*86400, *values] for i, (_, *values) in enumerate(self.rows[:30])]
        now = 29 * 86400 + 60
        frame = market.summarize(rows, "1d", now)
        self.assertEqual(frame["closed_count"], 29)
        self.assertTrue(frame["limited_history"])
        with self.assertRaises(ValueError):
            market.summarize(rows[2:], "1d", now)

    def test_events(self):
        for prices, event in [([100, 102, 99, 100], "sweep_high"),
                              ([100, 101, 98, 100], "sweep_low"),
                              ([100, 103, 99, 102], "break_up"),
                              ([100, 101, 97, 98], "break_down"),
                              ([100, 104, 98, 103], None), ([101, 102, 99, 101.1], None)]:
            with self.subTest(prices=prices):
                self.rows[-2][1:5] = prices
                events = market.summarize(self.rows, "5m", self.now)["structure_last40"]
                self.assertEqual([e[1] for e in events], [event] if event else [])

    def test_bad_bars(self):
        for rows in [self.rows[:-1], self.rows[10:], self.rows[:3] + self.rows[4:],
                     self.rows[:4] + self.rows[3:], list(reversed(self.rows))]:
            with self.assertRaises(ValueError):
                market.summarize(rows, "5m", self.now)
        self.rows[7][3] = float("nan")
        with self.assertRaises(ValueError):
            market.summarize(self.rows, "5m", self.now)

    def test_contract_filter_and_millisecond_conversion(self):
        meta = {"symbol": "TESTUSDT", "status": "TRADING", "contractType": "PERPETUAL",
                "filters": [{"filterType": "PRICE_FILTER", "tickSize": "0.1"}]}
        def data(path, **args):
            self.assertTrue(path.startswith("https://fapi.binance.com/fapi/v1/"))
            if path.endswith("exchangeInfo"):
                return {"symbols": [meta]}
            if path.endswith("time"):
                return {"serverTime": self.now * 1000}
            self.assertEqual(args["symbol"], "TESTUSDT")
            return [[0, 100, 101, 99, 100, 5, market.seconds(args["interval"])*1000-1]]
        with patch.object(market, "public", data), patch.object(market.time, "time", return_value=self.now):
            frames, tick, _ = market.binance(PERP)
            self.assertEqual(tick, "0.1")
            self.assertEqual(set(frames), {"1h", "5m"})
            meta["contractType"] = "CURRENT_QUARTER"
            with self.assertRaises(ValueError):
                market.binance(PERP)

    def test_fallback_identity_and_freshness(self):
        item = {"id": {**PERP, "interval": "FIVE_MINUTES", "type": "TRADE_SIDE_AGNOSTIC_AGG"},
                "columns": ["t", "open", "high", "low", "close", "volume"],
                "rows": [[market.iso(t), *vals] for t, *vals in self.rows],
                "summary": {"last_trade_at": market.iso(self.now)}}
        data = {"data": {"series": [item]}}
        self.assertEqual(market.openmarket(PERP, data, self.now)["5m"], self.rows)
        for listing, when in [(SPOT, self.now), (PERP, self.now+91), (PERP, self.now-20)]:
            with self.assertRaises(ValueError):
                market.openmarket(listing, data, when)


class Plans(unittest.TestCase):
    def test_exact_minima(self):
        p = plan.check(SPOT, "long", 99, 100, 98, 102, 101, 104)
        self.assertEqual(p["entry"], 100)
        self.assertEqual(p["gross_rr"], ["1:1.00", "1:2.00"])
        self.assertEqual(p["gross_rr_both_50_50"], "1:1.50")
        self.assertIsNone(p["adjusted_rr"])

    def test_both_thresholds_and_costs(self):
        for t1, t2, bps in [(101.9999, 105, 0), (102, 103.9999, 0), (102, 104, 1), (103, 104, 1)]:
            with self.assertRaisesRegex(ValueError, "fails"):
                plan.check(PERP, "long", 99, 100, 98, t1, 101, t2, cost_bps=bps)
        p = plan.check(PERP, "long", 99, 100, 98, 103, 101, 105, cost_bps=10)
        self.assertEqual(p["adjusted_rr"], ["1:1.38", "1:2.33"])

    def test_invalid(self):
        for args in [(SPOT, "short", 100, 101, 102, 98, 99, 96),
                     (PERP, "long", 99, 100, 99, 102, 101, 104),
                     (PERP, "long", 99, 100, 98, 102, 102, 104),
                     (PERP, "long", 99, 100, 98, 102, 98, 104),
                     (PERP, "long", 99, 100, 98, 104, 101, 104),
                     (PERP, "long", 99, 100, 98, 102, 101, 104.05, 0.1)]:
            with self.assertRaises(ValueError):
                plan.check(*args)

    def test_short_diagram_and_alerts(self):
        p = plan.check(PERP, "short", 100, 101, 102, 98, 99, 96)
        self.assertEqual(p["entry"], 100)
        box, zone, line = plan.diagram(p, PERP, "short", 600, 631, 3)["drawings"]
        self.assertEqual((box["points"][0]["price"], box["stop"], box["target"]), (100, 102, 98))
        self.assertEqual([x["price"] for x in zone["points"]], [100, 101])
        self.assertEqual(line["points"][0]["price"], 96)
        requests = plan.alerts(p, PERP, "short")
        self.assertTrue(all(a["symbol"] == "binance:TESTUSDT.P" and a["frequency"] == "once" for a in requests))
        self.assertEqual([a["condition"] for a in requests], ["cross_up", "cross_up", "cross_down", "cross_down"])
        for anchor in (300, 540, 900):
            with self.assertRaises(ValueError):
                plan.diagram(p, PERP, "short", anchor, 631, 3)

    def test_long_entry_direction_and_inside(self):
        for last, expected in [(101, ("100", "cross_down")), (98.5, ("99", "cross_up")),
                               (99, None), (99.5, None), (100, None)]:
            p = plan.check(SPOT, "long", 99, 100, 98, 102, last, 104)
            alerts = plan.alerts(p, SPOT, "long")
            self.assertEqual(len(alerts), 4 if expected else 3)
            if expected:
                self.assertEqual((alerts[0]["level"], alerts[0]["condition"]), expected)
            self.assertEqual([a["condition"] for a in alerts[-3:]], ["cross_down", "cross_up", "cross_up"])
