"""Offline regression checks. All prices are synthetic. No chart or account writes."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "uniflow-om" / "scripts"))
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
        self.assertEqual(PERP["interval"], "5m")
        self.assertEqual(PERP["rawSymbol"], "TESTUSDT")
        self.assertEqual(SPOT["category"], "SPOT")
        self.assertEqual(market.resolve("TESTUSDT", "1M")["interval"], "1m")
        self.assertEqual(market.resolve("TESTUSDT", "1D")["interval"], "1d")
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

    def test_month_of_daily_history_includes_open_bar(self):
        rows = [[i*86400, *values] for i, (_, *values) in enumerate(self.rows[:30])]
        now = 29 * 86400 + 60
        frame = market.summarize(rows, "1d", now)
        self.assertEqual(frame["closed_count"], 29)
        self.assertTrue(frame["limited_history"])
        with self.assertRaises(ValueError):
            market.summarize(rows[2:], "1d", now)
        limited = market.summarize(rows[-4:], "1d", now, context_only=True)
        self.assertIn("context_check_required", limited)
        self.assertNotIn("atr14", limited)
        self.assertEqual(limited["closed_count"], 3)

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

    def test_requests(self):
        req = market.requests(PERP)
        self.assertEqual(req["chart_create"], {"symbol": "TESTUSDT", "interval": "5m",
                                               "exchange": "BINANCE_FUTURES", "scratch": True})
        self.assertEqual([x["interval"] for x in req["candles"]], ["5m", "1h"])
        self.assertNotIn("gapfill", req["flow"][1])
        self.assertEqual(len(market.requests(SPOT)["flow"]), 1)
        self.assertEqual([x["metric"] for x in market.requests(SPOT)["context_metrics"]["queries"]],
                         ["book_imbalance"])
        self.assertEqual(req["profile"]["selector"]["quote"], "COIN")
        self.assertEqual(market.requests(market.resolve("TESTUSDT", "30m"))["profile"]["queries"][0]["params"]["bars"], 96)

    def test_half_hour(self):
        rows = [[900, 99, 100, 98, 99, 1], [1800, 100, 102, 97, 101, 10],
                [2700, 101, 104, 98, 103, 5], [3600, 103, 104, 102, 102, 1]]
        self.assertEqual(market.paired_bars(rows), [[1800, 100, 104, 97, 103, 15], rows[-1]])

    def test_closed_flow(self):
        def series(side, values):
            oi = side == "oi"
            return {"id": {"type": "OPEN_INTEREST_AGG" if oi else "TRADE_AGG",
                           "side": side, "interval": "FIVE_MINUTES"},
                    "unit": "coin", "columns": ["t", "close" if oi else "volume"],
                    "rows": [[market.iso(i*300), v] for i, v in enumerate(values)]}
        rows = [series("BUY", [2, 2, 2, 2, 4, 4, 4, 100000]),
                series("SELL", [1, 2, 2, 2, 1, 1, 1, 1]),
                series("oi", [100, 100, 100, 100, 101, 102, 103, 50])]
        result = market.closed_flow(rows, PERP, 2100)
        self.assertEqual(result["prior_3"]["cvd_coin"], 0)
        self.assertEqual(result["latest_3"]["cvd_coin"], 9)
        self.assertEqual(result["latest_3"]["taker_buy_ratio"], 0.8)
        self.assertEqual(result["latest_3"]["oi_coin_change_pct"], 3)
        rows[0]["rows"].pop(5)
        self.assertNotIn("cvd_coin", market.closed_flow(rows, PERP, 2100)["latest_3"])
        with self.assertRaises(ValueError):
            market.closed_flow(rows, SPOT, 2100)

    def test_market_identity_and_freshness(self):
        item = {"id": {**PERP, "interval": "FIVE_MINUTES", "type": "TRADE_SIDE_AGNOSTIC_AGG"},
                "columns": ["t", "open", "high", "low", "close", "volume"],
                "rows": [[market.iso(t), *vals] for t, *vals in self.rows],
                "summary": {"last_trade_at": market.iso(self.now)}}
        data = {"data": {"series": [item]}}
        self.assertEqual(market.openmarket(PERP, data, self.now)[0]["5m"], self.rows)
        for listing, when in [(SPOT, self.now), (PERP, self.now+91), (PERP, self.now-20)]:
            with self.assertRaises(ValueError):
                market.openmarket(listing, data, when)


class Plans(unittest.TestCase):
    def test_rejected_quote_can_have_a_valid_retest(self):
        for side, last, stop, tp2, edge, zone in [
            ("long", 101, 98, 104, "high <= 100", (99, 100)),
            ("short", 99, 102, 96, "low >= 100", (100, 101)),
        ]:
            with self.assertRaisesRegex(ValueError, edge):
                plan.check(PERP, side, last, last, stop, None, last, tp2)
            p = plan.check(PERP, side, *zone, stop, None, last, tp2)
            self.assertEqual(p["entry"], 100)
            self.assertEqual(p["last"], last)
            self.assertEqual(len(plan.alerts(p, PERP, side)), 1)

    def test_entry_limit_accounts_for_costs_and_tick_direction(self):
        for side, stop, tp1, tp2, edge, valid in [
            ("long", 98, 102, 104, "high <= 99.75", 99.75),
            ("short", 102, 98, 96, "low >= 100.25", 100.25),
        ]:
            with self.assertRaisesRegex(ValueError, edge):
                plan.check(PERP, side, 100, 100, stop, tp1, 100, tp2, tick=0.25, cost_bps=10)
            p = plan.check(PERP, side, valid, valid, stop, None, 100, tp2, tick=0.25, cost_bps=10)
            self.assertEqual(p["gross_rr"][0], "1:1.00")

    def test_future_break_then_retest_only(self):
        for side, low, high, stop, tp1, last, tp2 in [
            ("long", 99, 100, 98, 102, 95, 104),
            ("short", 100, 101, 102, 98, 105, 96),
        ]:
            args = (PERP, side, low, high, stop, tp1, last, tp2)
            with self.assertRaisesRegex(ValueError, "invalidation"):
                plan.check(*args)
            p = plan.check(*args, project_break=100)
            self.assertEqual(p["gross_rr"], ["1:1.00", "1:2.00"])
            self.assertEqual(plan.alerts(p, PERP, side), [])
            with self.assertRaisesRegex(ValueError, "Projected break"):
                plan.check(*args, project_break=95)
            with self.assertRaisesRegex(ValueError, "Projected break"):
                plan.check(PERP, side, low, high, stop, tp1, 100, tp2, project_break=100)
            with self.assertRaisesRegex(ValueError, "fails"):
                plan.check(*args, project_break=100, cost_bps=5)

    def test_exact_minima(self):
        p = plan.check(SPOT, "long", 99, 100, 98, 102, 101, 104)
        self.assertEqual(p["entry"], 100)
        self.assertEqual(p["gross_rr"], ["1:1.00", "1:2.00"])
        self.assertEqual(p["gross_rr_both_50_50"], "1:1.50")
        self.assertIsNone(p["adjusted_rr"])

    def test_first_target_fixed_even_with_extra_room_to_tp2(self):
        for side, low, high, stop, last, tp2, expected in [
            ("long", 99, 100, 98, 101, 107, 102),
            ("short", 100, 101, 102, 99, 93, 98),
        ]:
            p = plan.check(PERP, side, low, high, stop, None, last, tp2)
            self.assertEqual(p["targets"], [expected, tp2])
            self.assertEqual(p["gross_rr"], ["1:1.00", "1:3.50"])
            self.assertEqual(p["gross_rr_both_50_50"], "1:2.25")
            for delta in [-0.0001, 0.0001, 1]:
                with self.assertRaisesRegex(ValueError, "exactly 1R"):
                    plan.check(PERP, side, low, high, stop, expected + delta, last, tp2)
            p["targets"][0] += 1
            with self.assertRaisesRegex(ValueError, "exactly 1R"):
                plan.diagram(p, PERP, side, 600, 631, 3)

    def test_quote_past_one_r_cannot_use_a_more_distant_resistance(self):
        self.assertEqual(plan.first_target(145, 51), 239)
        with self.assertRaisesRegex(ValueError, "exactly 1R at 239"):
            plan.check(PERP, "long", 133, 145, 51, 357.9, 330, 415)
        with self.assertRaisesRegex(ValueError, "first target"):
            plan.check(PERP, "long", 133, 145, 51, None, 330, 415)

    def test_exact_price_before_costs_and_minimum_net_tp2(self):
        for t2, bps in [(103.9999, 0), (104, 1)]:
            with self.assertRaisesRegex(ValueError, "TP2 fails"):
                plan.check(PERP, "long", 99, 100, 98, None, 101, t2, cost_bps=bps)
        p = plan.check(PERP, "long", 99, 100, 98, None, 101, 105, cost_bps=10)
        self.assertEqual(p["targets"], [102, 105])
        self.assertEqual(p["adjusted_rr"], ["1:0.90", "1:2.33"])
        with self.assertRaisesRegex(ValueError, "costs consume"):
            plan.check(PERP, "long", 99, 100, 98, None, 101, 120, cost_bps=200)

    def test_invalid(self):
        for args in [(SPOT, "short", 100, 101, 102, 98, 99, 96),
                     (PERP, "long", 99, 100, 99, 102, 101, 104),
                     (PERP, "long", 99, 100, 98, 102, 102, 104),
                     (PERP, "long", 99, 100, 98, 102, 98, 104),
                     (PERP, "long", 99, 100, 98, 104, 101, 104),
                     (PERP, "long", 99, 100, 98, 102, 101, 104.05, 0.1)]:
            with self.assertRaises(ValueError):
                plan.check(*args)

    def test_short_diagram_and_entry_alert(self):
        p = plan.check(PERP, "short", 100, 101, 102, 98, 99, 96)
        self.assertEqual(p["entry"], 100)
        box, zone, line = plan.diagram(p, PERP, "short", 600, 631, 3)["drawings"]
        self.assertEqual(box["tool"], "ShortPosition")
        self.assertEqual({a["role"]:a["price"] for a in box["anchors"]}, {"entry":100,"target":96,"stop":102})
        self.assertEqual([a["time"] for a in box["anchors"]], [600000, 1500000, 1500000])
        self.assertEqual(zone["tool"], "Rectangle")
        self.assertEqual(line["tool"], "HorizontalRay")
        self.assertEqual([x["price"] for x in zone["anchors"]], [100, 101])
        self.assertEqual(line["anchors"][0]["price"], 98)
        self.assertEqual(line["text"], "TP1 1R  50%  98")
        self.assertNotIn("text", box)
        self.assertNotIn("text", zone)
        self.assertEqual(plan.alerts(p, PERP, "short"), [
            {"name": "UF TESTUSDT.P 5m SHORT Entry 100", "exchange": "BINANCE_FUTURES",
             "symbol": "TESTUSDT", "source": "price", "value": 100, "interval": "1m",
             "condition": "cross_up", "repeat": "once"}])
        for anchor in (300, 540, 900):
            with self.assertRaises(ValueError):
                plan.diagram(p, PERP, "short", anchor, 631, 3)
        with self.assertRaisesRegex(ValueError, "direction"):
            plan.diagram(p, PERP, "long", 600, 631, 3)

    def test_long_diagram_tracks_plan_and_exact_review_window(self):
        venue = market.resolve("TESTUSDT.P", "15M")
        p = plan.check(venue, "long", 99.25, 100.25, 98, None, 101, 105.5)
        for bars in [1, 3, 7]:
            chart = plan.diagram(p, venue, "long", 900, 915, bars)
            self.assertEqual(chart["review_by"], market.iso(900 + bars * 900))
            self.assertEqual([d["tool"] for d in chart["drawings"]],
                             ["LongPosition", "Rectangle", "HorizontalRay"])
            box, zone, line = chart["drawings"]
            end = (900 + max(bars, 2) * 900) * 1000
            self.assertEqual([(a["role"], a["time"], a["price"]) for a in box["anchors"]],
                             [("entry", 900000, 100.25), ("target", end, 105.5), ("stop", end, 98)])
            self.assertEqual([(a["time"], a["price"]) for a in zone["anchors"]],
                             [(900000, 99.25), (end, 100.25)])
            self.assertEqual(line["anchors"], [{"role": "point", "time": 900000, "price": 102.5}])
            self.assertEqual(line["style"]["lineStyle"], "dashed")
            self.assertNotIn("\n", line["text"])
            self.assertEqual(line["text"], "TP1 1R  50%  102.50")

    def test_only_near_entry_edge_in_either_direction(self):
        for venue, side, sl, tp1, tp2 in [(SPOT, "long", 98, 102, 104), (PERP, "short", 101, 97, 95)]:
            for last, expected in [(100.5, [(100, "cross_down")]), (98.5, [(99, "cross_up")]),
                                   (99, []), (99.5, []), (100, [])]:
                with self.subTest(side=side, last=last):
                    p = plan.check(venue, side, 99, 100, sl, tp1, last, tp2)
                    alerts = plan.alerts(p, venue, side)
                    self.assertEqual([(a["value"], a["condition"]) for a in alerts], expected)
                    self.assertTrue(all(a["exchange"] == venue["exchange"] for a in alerts))

    def test_entry_alert_expires_with_plan_and_can_be_disabled(self):
        argv = ["plan.py", "TESTUSDT.P", "5M", "long", "100", "100", "98",
                "--tp2", "104", "--last", "101", "--anchor", market.iso(600), "--valid-bars", "2"]
        with patch.object(plan.time, "time", return_value=631), patch.object(sys, "argv", argv):
            result = plan.main()
            self.assertEqual(result["review_by"], market.iso(1200))
            self.assertEqual([a["expires_at"] for a in result["alert_requests"]], [result["review_by"]])
            self.assertEqual([d["tool"] for d in result["drawings"]], ["LongPosition", "HorizontalRay"])
            self.assertEqual(result["drawings"][0]["anchors"][1]["price"], 104)
            argv.append("--no-alerts")
            muted = plan.main()
            self.assertEqual(muted["alert_requests"], [])
            self.assertEqual(muted["drawings"], result["drawings"])
            self.assertEqual(muted["targets"], result["targets"])
