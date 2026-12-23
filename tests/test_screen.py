"""Offline OpenMarket screening tests using synthetic responses."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "uniflow-om" / "scripts"))
import market
import screen

NOW = 1798027200


def listings(symbols, spot=False):
    exchange, category = screen.venue(spot)
    listing = {"scope": f"{exchange} {category} markets", "scanned": 800, "matched": 110,
               "columns": ["rawSymbol", "volume24hUsd", "volumeChange24h", "ageDays", "lastPrice"],
               "rows": [[s, 100_000_000, 0.2, 30, 100] for s in symbols]}
    metadata = {"symbols": [{"rawSymbol": s, "exchange": exchange, "category": category,
                             "assetClass": "ASSET_CLASS_CRYPTO"} for s in symbols]}
    return listing, metadata


def observations(moves, spot=False):
    batch = screen.shortlist(*listings(moves, spot), spot)
    readings = []
    for i, (metric, tf) in enumerate(screen.METRICS):
        readings.append({"metric": metric, "asOf": market.iso(NOW), "scanned": {"partial": False},
                         "selector": {"exchange": batch["exchange"], "quote": "USD",
                                      "interval": market.OM_INTERVAL[tf]},
                         "unit": "percent_points" if metric == "delta_pct" else "price",
                         "rows": [{"symbol": s, "ok": True, "value": (*changes, 1, 100)[i],
                                   "data_age_seconds": 0} for s, changes in moves.items()]})
    return batch, readings


class Screening(unittest.TestCase):
    def test_venue_and_crypto_filter(self):
        symbols = ["GOODUSDT", "ETFUSDT", "WRONGUSDT", "NEWUSDT", "THINUSDT", "BADUSDT",
                   "TESTUSDC", "UNKNOWNUSDT"]
        listing, metadata = listings(symbols)
        metadata["symbols"][1]["assetClass"] = "ASSET_CLASS_ETF"
        metadata["symbols"][2]["exchange"] = "BINANCE"
        metadata["symbols"].pop()
        listing["rows"][3][3] = 6
        listing["rows"][4][1] = screen.MIN_VOLUME - 1
        listing["rows"][5][4] = 0
        result = screen.shortlist(listing, metadata, False)
        self.assertEqual(list(result["pool"]), ["GOODUSDT"])
        self.assertEqual(result["matched"], 110)
        self.assertEqual(len(result["metric_screen"]), 5)
        for req in result["metric_screen"]:
            self.assertEqual(req["universe"]["symbols"], ["GOODUSDT"])
        with self.assertRaises(ValueError):
            screen.shortlist(listing, metadata, True)

    def test_growth_slots_and_empty_pool(self):
        listing, meta = listings([f"TEST{i:02}USDT" for i in range(40)])
        for i, row in enumerate(listing["rows"]):
            row[1] -= i
            row[2] = i / 10
        result = screen.shortlist(listing, meta, False)
        self.assertEqual(len(result["pool"]), 32)
        self.assertIn("TEST23USDT", result["pool"])
        self.assertNotIn("TEST24USDT", result["pool"])
        self.assertIn("TEST39USDT", result["pool"])
        self.assertEqual(screen.shortlist(listing, {"symbols": []}, False)["metric_screen"], [])

    def test_neutral_perpetual_ranking_and_long_only_spot(self):
        moves = {"AUSDT": (-1, -1, -1), "BUSDT": (1, 1, 1)}
        batch, readings = observations(moves)
        ranked = screen.rank(batch, readings[::-1], False, NOW)["candidates"]
        self.assertEqual([r["pair"] for r in ranked], ["AUSDT.P", "BUSDT.P"])
        self.assertEqual(ranked[0]["priority"], ranked[1]["priority"])
        self.assertEqual(ranked[0]["volume_change_pct"], 20)
        spot = screen.rank(*observations(moves, True), True, NOW)
        self.assertEqual([r["pair"] for r in spot["candidates"]], ["BUSDT"])
        self.assertEqual(screen.universe(True)["market_screen"]["category"], "SPOT")

    def test_wait_for_weak_conflicting_and_exhausted_moves(self):
        result = screen.rank(*observations({"AUSDT": (1, 0.2, 1), "BUSDT": (1, -1, 1),
                                            "CUSDT": (1, 4.5, 1)}), False, NOW)
        self.assertEqual(result["covered"], 3)
        self.assertEqual(result["status"], "WAIT")
        self.assertEqual(result["candidates"], [])

    def test_partial_stale_and_invalid_data(self):
        batch, readings = observations({"AUSDT": (1, 1, 1), "BUSDT": (1, 1, 1)})
        readings[0]["rows"][0]["data_age_seconds"] = 299
        readings[1]["scanned"]["partial"] = True
        readings[1]["skipped"] = [{"symbol": "BUSDT"}]
        readings[1]["rows"].pop()
        result = screen.rank(batch, readings, False, NOW + 2)
        self.assertEqual(result["covered"], 0)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["partial"]["delta_pct/15m"]["skipped"], 1)
        self.assertEqual(result["candidates"], [])
        with self.assertRaisesRegex(ValueError, "expired"):
            screen.rank(batch, readings, False, NOW + 301)
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            screen.rank(batch, readings[:-1], False, NOW)
        readings[0]["selector"]["exchange"] = "BINANCE"
        with self.assertRaisesRegex(ValueError, "exchange"):
            screen.rank(batch, readings, False, NOW)

    def test_limit_finalists(self):
        batch, readings = observations({f"T{i}USDT": (1, 0.5 + i / 10, 1) for i in range(7)})
        ranked = screen.rank(batch, readings, False, NOW)
        self.assertEqual(ranked["status"], "REVIEW")
        self.assertEqual(ranked["qualified_for_review"], 7)
        self.assertEqual([r["pair"] for r in ranked["candidates"]], ["T6USDT.P", "T5USDT.P", "T4USDT.P"])

    def test_tiny_atr_does_not_promote_flat_pairs(self):
        batch, readings = observations({"FLATUSDT": (0.001, 0.005, 0.002)}, True)
        readings[3]["rows"][0]["value"] = 0.00008
        readings[4]["rows"][0]["value"] = 1
        result = screen.rank(batch, readings, True, NOW)
        self.assertEqual(result["covered"], 1)
        self.assertEqual(result["candidates"], [])
        readings[3]["rows"][0]["value"] = 0
        self.assertEqual(screen.rank(batch, readings, True, NOW)["status"], "WAIT")


def candles(tf, count=64, when=NOW):
    step = market.seconds(tf)
    offset = 345600 if tf == "1w" else 0
    anchor = when - (when - offset) % step
    rows = []
    for i in range(count, -1, -1):
        close = 100 - i * 0.5
        rows.append([market.iso(anchor - i * step), close - 0.5, close + 1, close - 1, close,
                     20 if i <= 3 else 10])
    rows[-1][1:] = [100, 500, 1, 2, 999999]
    return {"series": [{"id": {"type": "TRADE_SIDE_AGNOSTIC_AGG", "interval": market.OM_INTERVAL[tf],
                               "exchange": "BINANCE_FUTURES", "category": "PERPETUAL", "rawSymbol": "TESTUSDT"},
                        "columns": ["t", "open", "high", "low", "close", "volume"], "rows": rows,
                        "summary": {"last_trade_at": market.iso(when)}}]}


class Timeframes(unittest.TestCase):
    def test_full_map_excludes_live_bar_and_marks_short_history(self):
        requests = screen.frame_requests("TESTUSDT.P")
        self.assertEqual(len(requests), 7)
        self.assertEqual(requests[-1]["interval"], "1m")
        data = [candles(req["interval"], 3 if req["interval"] == "1w" else 64) for req in requests]
        result = screen.frame_map("TESTUSDT.P", data, NOW)
        frames = result["frames"]
        self.assertEqual(set(frames), set(market.CONTEXT))
        self.assertEqual(result["retry_points"], [])
        self.assertEqual(frames["15m"]["relative_volume"], 2)
        self.assertEqual(frames["15m"]["move_atr"], 0.75)
        self.assertEqual(frames["15m"]["efficiency"], 1)
        self.assertEqual(frames["30m"]["closed"], 32)
        self.assertEqual(frames["30m"]["relative_volume"], 1.5)
        self.assertEqual(frames["1w"]["status"], "limited history")
        self.assertNotIn("move_atr", frames["1w"])

    def test_stale_source_and_derived_interval_share_one_retry(self):
        data = [candles(tf, when=NOW - 1 if tf == "15m" else NOW) for tf in screen.WINDOWS]
        result = screen.frame_map("TESTUSDT.P", data, NOW)
        self.assertEqual(set(result["missing"]), {"15m", "30m"})
        self.assertEqual([req["interval"] for req in result["retry_points"]], ["15m"])
        self.assertIsNone(result["review_interval"])
        fixed = [candles("15m") if item["series"][0]["id"]["interval"] == "FIFTEEN_MINUTES" else item
                 for item in data]
        self.assertIsNotNone(screen.frame_map("TESTUSDT.P", fixed, NOW)["review_interval"])

    def test_mismatched_venue_and_short_baseline(self):
        self.assertIsNone(screen.frame_map("TESTUSDT", [candles("15m")], NOW)["review_interval"])
        data = [candles("15m", 10), candles("1h"), candles("4h")]
        self.assertIsNone(screen.frame_map("TESTUSDT.P", data, NOW)["review_interval"])

    def test_default_and_stronger_interval(self):
        frames = {tf: {"move_atr": 1, "efficiency": 0.8, "relative_volume": 1.2} for tf in market.CONTEXT}
        frames["1h"]["relative_volume"] = 1.4
        self.assertEqual(screen.timing(frames, False), "15m")
        frames["1h"]["relative_volume"] = 2
        self.assertEqual(screen.timing(frames, False), "1h")
        for row in frames.values():
            row["move_atr"] = -1
        self.assertIsNone(screen.timing(frames, True))
        self.assertEqual(screen.timing(frames, False), "1h")

    def test_contradictory_or_missing_context(self):
        impulse = {"move_atr": 1, "efficiency": 1, "relative_volume": 2}
        self.assertIsNone(screen.timing({"1m": impulse, "15m": impulse}, False))
        self.assertIsNone(screen.timing({"15m": impulse, "1h": {"move_atr": -0.8}}, False))
        for condition in [{"move_atr": 3}, {"efficiency": 0.2}, {"relative_volume": 0.3}]:
            self.assertIsNone(screen.timing({"15m": {**impulse, **condition}, "1h": impulse}, False))
