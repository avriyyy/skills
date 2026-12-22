import { For, createSignal, onMount, onCleanup } from "solid-js";
import sun from "./icons/sun.svg";
import moon from "./icons/moon.svg";
import "./theme-switch.css";

const accents = ["Sky", "Peach", "Sage", "Mist"];
const colors = [
  ["#95dcff", "#c6b4ff"],
  ["#ffb596", "#ffe1ac"],
  ["#8edac5", "#c8e58d"],
  ["#c4cbd7", "#ebedf6"],
];
export function ThemeSwitch(props: {
  onMode: (mode: "light" | "dark") => void;
}) {
  const [dark, setDark] = createSignal(false),
    [active, setActive] = createSignal(0),
    [open, show] = createSignal(false);
  let host!: HTMLDivElement, button!: HTMLButtonElement;
  function apply(n: number, d: boolean, persist = true) {
    setActive(n);
    setDark(d);
    const root = document.documentElement;
    root.dataset.glassart = accents[n].toLowerCase();
    const mode = d ? "dark" : "light";
    root.style.colorScheme = mode;
    root.dataset.theme = mode;
    props.onMode(mode);
    if (persist)
      try {
        localStorage.setItem(
          "ga.preferences",
          JSON.stringify({ accent: accents[n], mode }),
        );
      } catch {}
  }
  onMount(() => {
    let n = 0,
      d = matchMedia("(prefers-color-scheme:dark)").matches;
    try {
      const stored = JSON.parse(
        localStorage.getItem("ga.preferences") || "null",
      );
      if (stored) {
        n = Math.max(0, accents.indexOf(stored.accent));
        d = stored.mode === "dark";
      }
    } catch {}
    apply(n, d, false);
    const outside = (e: Event) => {
      if (!host.contains(e.target as Node)) show(false);
    };
    const escape = (e: KeyboardEvent) => {
      if (e.key === "Escape" && open()) {
        show(false);
        button.focus();
      }
    };
    document.addEventListener("pointerdown", outside);
    document.addEventListener("keydown", escape);
    onCleanup(() => {
      document.removeEventListener("pointerdown", outside);
      document.removeEventListener("keydown", escape);
    });
  });
  function choose(i: number) {
    apply(i, dark());
    show(false);
    button.focus();
  }
  return (
    <div
      ref={host}
      class="ga-picker"
      onPointerLeave={(e) => {
        if (e.pointerType === "mouse") show(false);
      }}
      onFocusOut={(e) => {
        if (e.relatedTarget && !host.contains(e.relatedTarget as Node))
          show(false);
      }}
    >
      <button
        ref={button}
        class="ga-mode"
        aria-label="Dark mode"
        aria-pressed={dark()}
        aria-expanded={open()}
        aria-controls="ga-choices"
        onPointerEnter={(e) => {
          if (e.pointerType === "mouse") show(true);
        }}
        onKeyDown={(e) => {
          if (e.key === "ArrowDown") {
            e.preventDefault();
            show(true);
            host
              .querySelector<SVGPathElement>("[aria-pressed=true][role=button]")
              ?.focus();
          }
        }}
        onClick={() => apply(active(), !dark())}
      >
        <img alt="" width="20" height="20" src={dark() ? sun : moon} />
      </button>
      <button
        class="ga-expand"
        aria-label="Choose accent"
        aria-expanded={open()}
        aria-controls="ga-choices"
        onClick={() => show(!open())}
      >
        ⌄
      </button>
      <div class="ga-fan" id="ga-choices" hidden={!open()}>
        <svg viewBox="-84 -2 168 86" role="group" aria-label="Accent">
          <For each={accents}>
            {(name, i) => {
              const angle = () => ((157.5 - 45 * i()) * Math.PI) / 180;
              return (
                <>
                  <defs>
                    <linearGradient id={"ga-" + name} x2="1" y2="1">
                      <stop stop-color={colors[i()][0]} />
                      <stop offset="1" stop-color={colors[i()][1]} />
                    </linearGradient>
                  </defs>
                  <path
                    d="M0 0H-80A80 80 0 0 0 -56.569 56.569Z"
                    transform={"rotate(" + -45 * i() + ")"}
                    fill={"url(#ga-" + name + ")"}
                    role="button"
                    tabindex="0"
                    aria-label={name}
                    aria-pressed={active() === i()}
                    onPointerEnter={(e) => {
                      if (e.pointerType === "mouse" && active() !== i())
                        apply(i(), dark());
                    }}
                    onClick={() => choose(i())}
                    onKeyDown={(e) => {
                      if (["Enter", " "].includes(e.key)) {
                        e.preventDefault();
                        choose(i());
                      }
                    }}
                  >
                    <title>{name}</title>
                  </path>
                  <text
                    x={53 * Math.cos(angle())}
                    y={53 * Math.sin(angle()) + 6}
                    text-anchor="middle"
                    aria-hidden="true"
                  >
                    {active() === i() ? "✓" : ""}
                  </text>
                </>
              );
            }}
          </For>
        </svg>
      </div>
    </div>
  );
}
