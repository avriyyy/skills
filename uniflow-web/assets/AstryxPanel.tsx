// Solid entry. Keep the React renderer in a separate, lazy-loaded .ts module.
import { createEffect, createSignal, onCleanup, onMount, Show } from "solid-js"
import type { PanelProps, mountPanel } from "./panel"

export function AstryxPanel(props: PanelProps) {
  let host!: HTMLDivElement
  let disposed = false
  const [panel, setPanel] = createSignal<ReturnType<typeof mountPanel>>()
  const [failed, setFailed] = createSignal(false)

  onMount(async () => {
    try {
      const { mountPanel } = await import("./panel")
      if (!disposed) setPanel(mountPanel(host, () => setFailed(true)))
    } catch {
      if (!disposed) setFailed(true)
    }
  })
  createEffect(() => {
    panel()?.update({ mode: props.mode, label: props.label, onAction: props.onAction })
  })
  onCleanup(() => {
    disposed = true
    panel()?.dispose()
  })

  return (
    <>
      <div ref={host} />
      <Show when={failed()}>
        <button type="button" onClick={() => props.onAction()}>{props.label}</button>
      </Show>
    </>
  )
}
