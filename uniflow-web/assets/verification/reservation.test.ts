import { differs, oracleProperty, pass } from "@tanstack/oracles"
import { newSlot } from "./reservation"

oracleProperty({
  id: "booking-first-owner",
  owns: ["reservation.ts"],
  law: {
    statement: "The first successful reservation keeps the slot across retries and later attempts.",
    authority: "BOOK-1, single slot example",
    limits: "Sequential calls only. No cancellation, storage, network or concurrent database writes.",
  },
  histories: ["A", "AA", "AB", "BA", "ABB", "ABA", "BAA"],
  label: history => history,
  model: history => history[0],
  driver(history, observe) {
    const slot = newSlot()
    for (const id of history) slot.reserve(id)
    observe("owner", slot.read())
  },
  check(_plan, trace, expected) {
    return differs("owner", "first owner", trace[0]?.value, expected) ?? pass
  },
  calibrations: [{
    name: "overwrite with last caller",
    law: "first owner",
    driver(history, observe) { observe("owner", history.at(-1)) },
  }],
})
