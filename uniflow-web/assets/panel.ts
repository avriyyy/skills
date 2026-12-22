// React-only island. Using createElement keeps this file out of Solid's JSX transform.
import { createElement as h } from "react"
import { createRoot } from "react-dom/client"
import { Theme } from "@astryxdesign/core/theme"
import { Button } from "@astryxdesign/core/Button"
import { glassflowTheme } from "./glassflow-icons"

export type PanelProps = {
  mode: "light" | "dark"
  label: string
  onAction: () => void
}

export function mountPanel(host: HTMLElement, onError: () => void) {
  const root = createRoot(host, { onUncaughtError: onError })
  return {
    update({ mode, label, onAction }: PanelProps) {
      const action = h(Button, { label, variant: "primary", onClick: onAction })
      root.render(h(Theme, { theme: glassflowTheme, mode, children: action }))
    },
    dispose() {
      root.unmount()
    },
  }
}
