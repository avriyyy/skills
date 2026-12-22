// Small test subject only. Replace with the real service boundary for product work.
export function newSlot() {
  let owner: string | undefined
  return {
    reserve(id: string) { owner ??= id },
    read() { return owner ?? null },
  }
}
