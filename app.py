# File: app.py
# Run locally (Pydroid 3 / Python 3) -> Open http://127.0.0.1:8080 in Chrome
# Ready for Render.com Web Service (Start Command: python app.py)
# Optional local avatars in avatars/:
#   Instagram.png, tiktok.png, telegram.png, discord.png, roblox.png, ml.png

import html as html_lib
import json
import mimetypes
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", "8080"))
BASE_DIR = Path(__file__).resolve().parent
AVATARS_DIR = BASE_DIR / "avatars"

PROFILE = {
    "display_name": "Xing Du",
    "instagram": {
        "handle": "@ziroslftk",
        "profile_url": "https://www.instagram.com/ziroslftk?bqrl=Y3hmMzA0aTdrcHFy",
        "message_url": "https://ig.me/m/ziroslftk",
    },
    "accounts": [
        {
            "id": "ig",
            "category": "social",
            "platform": "Instagram",
            "handle": "@ziroslftk",
            "meta": "Direct DM & Profile",
            "url": "https://www.instagram.com/ziroslftk?bqrl=Y3hmMzA0aTdrcHFy",
            "message_url": "https://ig.me/m/ziroslftk",
            "copy_value": "https://www.instagram.com/ziroslftk?bqrl=Y3hmMzA0aTdrcHFy",
            "copy_label": "Copy IG",
            "action_label": "Open IG",
            "avatar_file": "Instagram.png",
            "badge_bg": "linear-gradient(135deg, #f58529, #dd2a7b, #8134af)",
            "badge_text": "IG",
            "is_ig": True,
        },
        {
            "id": "tiktok",
            "category": "social",
            "platform": "TikTok",
            "handle": "@casstheycntrn",
            "meta": "Creator / Clips",
            "url": "https://www.tiktok.com/@casstheycntrn",
            "copy_value": "casstheycntrn",
            "copy_label": "Copy",
            "action_label": "Open TikTok",
            "avatar_file": "tiktok.png",
            "badge_bg": "#0b0b0d",
            "badge_text": "♪",
        },
        {
            "id": "telegram",
            "category": "social",
            "platform": "Telegram",
            "handle": "@NDwrx",
            "meta": "Direct DM",
            "url": "https://t.me/NDwrx",
            "copy_value": "@NDwrx",
            "copy_label": "Copy",
            "action_label": "Open TG",
            "avatar_file": "telegram.png",
            "badge_bg": "linear-gradient(180deg, #37aee2, #1e96c8)",
            "badge_text": "✈",
        },
        {
            "id": "discord",
            "category": "social",
            "platform": "Discord",
            "handle": "ziroslf",
            "meta": "Username",
            "url": "https://discord.com/users",
            "copy_value": "ziroslf",
            "copy_label": "Copy",
            "action_label": "Discord",
            "avatar_file": "discord.png",
            "badge_bg": "#5865f2",
            "badge_text": "DC",
        },
        {
            "id": "roblox",
            "category": "gaming",
            "platform": "Roblox",
            "handle": "Yataki20",
            "meta": "Gaming Profile",
            "url": "https://www.roblox.com/search/users?keyword=Yataki20",
            "copy_value": "Yataki20",
            "copy_label": "Copy",
            "action_label": "Roblox",
            "avatar_file": "roblox.png",
            "badge_bg": "rgba(255,255,255,0.16)",
            "badge_text": "RB",
        },
        {
            "id": "ml",
            "category": "gaming",
            "platform": "Mobile Legends",
            "handle": "Xing Du",
            "meta": "ID: 974471349",
            "url": "https://m.mobilelegends.com/",
            "copy_value": "974471349",
            "copy_label": "Copy ID",
            "secondary_copy_value": "Xing Du",
            "secondary_copy_label": "Copy User",
            "action_label": "MLBB",
            "avatar_file": "ml.png",
            "badge_bg": "rgba(255,255,255,0.16)",
            "badge_text": "ML",
        },
    ],
}


def esc(val: str) -> str:
    return html_lib.escape(val, quote=True)


def build_cards_html() -> str:
    cards = []
    for idx, acc in enumerate(PROFILE["accounts"]):
        delay = idx * 80
        avatar_path = AVATARS_DIR / acc["avatar_file"]
        has_local = avatar_path.is_file()
        avatar_inner = (
            f'<img class="avatar-img" src="/avatars/{esc(acc["avatar_file"])}" alt="{esc(acc["platform"])} icon" loading="lazy" />'
            if has_local
            else f'<div class="avatar-badge" style="background:{esc(acc["badge_bg"])}">{esc(acc["badge_text"])}</div>'
        )

        buttons = [
            f'<a class="btn btn-primary" href="{esc(acc["url"])}" target="_blank" rel="noopener noreferrer">'
            f'<span>{esc(acc["action_label"])}</span><span class="arrow">↗</span></a>'
        ]
        if acc.get("is_ig"):
            buttons.append(
                f'<a class="btn btn-soft" href="{esc(acc["message_url"])}" target="_blank" rel="noopener noreferrer">Message</a>'
            )
        if acc.get("secondary_copy_value"):
            buttons.append(
                f'<button class="btn btn-soft" type="button" data-copy="{esc(acc["secondary_copy_value"])}" '
                f'data-toast="Copied User: {esc(acc["secondary_copy_value"])}">'
                f'<span class="btn-label">{esc(acc["secondary_copy_label"])}</span></button>'
            )

        copy_val = acc["copy_value"]
        copy_label = acc.get("copy_label", "Copy")
        buttons.append(
            f'<button class="btn btn-ghost" type="button" data-copy="{esc(copy_val)}" '
            f'data-toast="Copied: {esc(copy_val)}"><span class="btn-label">{esc(copy_label)}</span></button>'
        )

        actions_class = "actions actions-multi" if len(buttons) >= 3 else "actions actions-two"
        actions_html = "\n                ".join(buttons)

        cards.append(
            f"""
            <article class="glass-card reveal" data-category="{esc(acc["category"])}" style="--delay:{delay}ms">
              <div class="card-top">
                <div class="identity">
                  <div class="avatar-ring">{avatar_inner}</div>
                  <div class="info-col">
                    <div class="platform">{esc(acc["platform"])}</div>
                    <div class="handle">{esc(acc["handle"])}</div>
                    <div class="meta">{esc(acc["meta"])}</div>
                  </div>
                </div>
                <span class="pill">{esc(acc["category"].upper())}</span>
              </div>
              <div class="{actions_class}">
                {actions_html}
              </div>
            </article>
            """
        )
    return "\n".join(cards)


def render_html() -> str:
    cards_html = build_cards_html()
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <title>{esc(PROFILE["display_name"])}</title>
  <style>
    :root {{
      --glass-top: rgba(255, 255, 255, 0.14);
      --glass-bottom: rgba(11, 11, 15, 0.80);
      --border-soft: rgba(255, 255, 255, 0.24);
      --border-glow: rgba(255, 255, 255, 0.72);
      --text-main: #ffffff;
      --text-muted: rgba(255, 255, 255, 0.76);
      --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
      --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
    }}

    * {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}
    html {{ scroll-behavior: smooth; }}

    body {{
      margin: 0;
      min-height: 100dvh;
      color: var(--text-main);
      background:
        radial-gradient(ellipse 90% 55% at 50% -14%, rgba(255, 255, 255, 0.22), transparent 65%),
        radial-gradient(circle at 86% 26%, rgba(255, 255, 255, 0.11), transparent 46%),
        radial-gradient(circle at 14% 78%, rgba(255, 255, 255, 0.09), transparent 50%),
        linear-gradient(180deg, #07070a 0%, #111116 52%, #060608 100%);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
      overflow-x: hidden;
    }}

    .progress-bar {{
      position: fixed;
      top: 0;
      left: 0;
      height: 3px;
      width: 0%;
      background: linear-gradient(90deg, rgba(255,255,255,0.35), #ffffff);
      box-shadow: 0 0 12px rgba(255,255,255,0.7);
      z-index: 60;
      transition: width 90ms linear;
    }}

    .aurora {{
      position: fixed;
      inset: -26%;
      z-index: -1;
      pointer-events: none;
      background:
        radial-gradient(circle at 22% 24%, rgba(255,255,255,0.12), transparent 42%),
        radial-gradient(circle at 78% 64%, rgba(255,255,255,0.09), transparent 48%);
      animation: auroraDrift 18s ease-in-out infinite alternate;
    }}
    @keyframes auroraDrift {{
      0% {{ transform: translate3d(-2.5%, -2%, 0) scale(1); }}
      100% {{ transform: translate3d(2.5%, 3%, 0) scale(1.1); }}
    }}

    .shell {{
      width: 100%;
      max-width: 640px;
      margin: 0 auto;
      padding: 52px 20px 120px;
      display: flex;
      flex-direction: column;
      gap: 26px;
    }}

    .glass-card {{
      position: relative;
      background: linear-gradient(155deg, var(--glass-top), var(--glass-bottom));
      backdrop-filter: blur(26px) saturate(140%);
      -webkit-backdrop-filter: blur(26px) saturate(140%);
      border: 1px solid var(--border-soft);
      border-radius: 30px;
      padding: 28px 24px;
      box-shadow:
        0 22px 54px rgba(0, 0, 0, 0.52),
        inset 0 1px 0 rgba(255, 255, 255, 0.38);
      overflow: hidden;
      transition: transform 480ms var(--ease-out), border-color 320ms ease, box-shadow 480ms ease;
    }}
    .glass-card::after {{
      content: "";
      position: absolute;
      inset: 0;
      left: -150%;
      width: 65%;
      background: linear-gradient(90deg, transparent, rgba(255,255,255,0.22), transparent);
      transform: skewX(-22deg);
      transition: left 980ms var(--ease-out);
      pointer-events: none;
    }}
    .glass-card:hover {{
      transform: translateY(-6px) scale(1.008);
      border-color: var(--border-glow);
      box-shadow: 0 30px 66px rgba(0, 0, 0, 0.66), inset 0 1px 0 rgba(255, 255, 255, 0.62);
    }}
    .glass-card:hover::after {{ left: 170%; }}

    .reveal {{
      opacity: 0;
      transform: translateY(32px) scale(0.97);
      transition: opacity 760ms var(--ease-out), transform 760ms var(--ease-out);
      transition-delay: var(--delay, 0ms);
    }}
    .reveal.is-visible {{ opacity: 1; transform: translateY(0) scale(1); }}

    .hero {{ padding: 34px 28px; }}
    .eyebrow {{
      display: inline-flex;
      align-items: center;
      gap: 9px;
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 11px;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      background: rgba(255, 255, 255, 0.14);
      border: 1px solid rgba(255, 255, 255, 0.30);
      margin-bottom: 18px;
    }}
    .dot {{
      width: 8px; height: 8px; border-radius: 999px; background: #fff;
      box-shadow: 0 0 14px #fff; animation: pulseDot 2.4s ease-in-out infinite;
    }}
    @keyframes pulseDot {{
      0%, 100% {{ transform: scale(0.85); opacity: 0.65; }}
      50% {{ transform: scale(1.32); opacity: 1; }}
    }}
    h1 {{ margin: 0; font-size: clamp(38px, 8.5vw, 52px); line-height: 1.03; letter-spacing: -0.03em; }}

    .hero-bar {{
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      margin-top: 24px;
    }}
    .chip {{
      appearance: none;
      border: 1px solid rgba(255,255,255,0.34);
      background: rgba(255,255,255,0.12);
      color: #ffffff;
      border-radius: 999px;
      min-height: 42px;
      padding: 10px 18px;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.02em;
      white-space: nowrap;
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      transition: transform 280ms var(--ease-spring), background 220ms ease, color 220ms ease;
    }}
    .chip.active, .chip:hover {{
      background: #ffffff;
      color: #09090c;
      border-color: #ffffff;
      transform: translateY(-2px);
    }}
    .chip:active {{ transform: scale(0.94); }}

    .card-top {{ display: flex; justify-content: space-between; align-items: center; gap: 14px; }}
    .identity {{ display: flex; align-items: center; gap: 18px; min-width: 0; }}
    .info-col {{ min-width: 0; }}

    .avatar-ring {{
      width: 68px;
      height: 68px;
      border-radius: 999px;
      padding: 2.5px;
      background: linear-gradient(145deg, rgba(255,255,255,0.95), rgba(255,255,255,0.16));
      box-shadow: 0 10px 24px rgba(0, 0, 0, 0.45);
      flex-shrink: 0;
      transition: transform 420ms var(--ease-spring);
    }}
    .glass-card:hover .avatar-ring {{ transform: scale(1.06) rotate(-2deg); }}
    .avatar-img, .avatar-badge {{
      width: 100%;
      height: 100%;
      border-radius: 999px;
      object-fit: cover;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #ffffff;
      font-weight: 800;
      font-size: 19px;
    }}
    .platform {{ font-size: 12px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--text-muted); }}
    .handle {{ font-size: 23px; font-weight: 700; margin-top: 4px; word-break: break-word; }}
    .meta {{ font-size: 13.5px; color: rgba(255,255,255,0.78); margin-top: 4px; }}

    .pill {{
      font-size: 10.5px;
      font-weight: 700;
      letter-spacing: 0.13em;
      padding: 6px 12px;
      border-radius: 999px;
      border: 1px solid rgba(255,255,255,0.32);
      background: rgba(255,255,255,0.12);
      color: rgba(255,255,255,0.95);
      flex-shrink: 0;
    }}

    .actions {{
      display: grid;
      gap: 12px;
      margin-top: 24px;
    }}
    .actions-two {{
      grid-template-columns: minmax(0, 1.35fr) minmax(112px, 0.85fr);
    }}
    .actions-multi {{
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }}
    @media (min-width: 520px) {{
      .actions-multi {{
        grid-template-columns: repeat(3, minmax(0, 1fr));
      }}
    }}

    .btn {{
      position: relative;
      appearance: none;
      border: 1px solid rgba(255, 255, 255, 0.42);
      border-radius: 16px;
      min-height: 46px;
      padding: 12px 16px;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.01em;
      white-space: nowrap;
      text-decoration: none;
      cursor: pointer;
      overflow: hidden;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      transition: transform 280ms var(--ease-spring), background 220ms ease, color 220ms ease, border-color 220ms ease;
    }}
    .btn-primary {{
      background: #ffffff;
      color: #09090c;
      border-color: #ffffff;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.28);
    }}
    .btn-primary:hover {{ background: #f4f4f6; transform: translateY(-2px); }}
    .btn-primary:hover .arrow {{ transform: translate(3px, -3px); }}
    .arrow {{ transition: transform 260ms var(--ease-spring); }}

    .btn-soft {{
      background: rgba(255, 255, 255, 0.22);
      color: #ffffff;
      border-color: rgba(255, 255, 255, 0.48);
    }}
    .btn-soft:hover {{ background: rgba(255, 255, 255, 0.34); transform: translateY(-2px); }}

    .btn-ghost {{
      background: rgba(6, 6, 9, 0.68);
      color: #ffffff;
      border-color: rgba(255, 255, 255, 0.42);
    }}
    .btn-ghost:hover {{ background: rgba(255, 255, 255, 0.24); transform: translateY(-2px); }}
    .btn:active {{ transform: scale(0.95); }}

    .btn.copied {{
      background: #ffffff;
      color: #09090c;
      border-color: #ffffff;
      animation: copyPop 460ms var(--ease-spring);
    }}
    @keyframes copyPop {{
      0% {{ transform: scale(0.92); }}
      55% {{ transform: scale(1.06); }}
      100% {{ transform: scale(1); }}
    }}

    .ripple {{
      position: absolute;
      border-radius: 999px;
      transform: scale(0);
      background: rgba(255, 255, 255, 0.55);
      animation: rippleAnim 620ms var(--ease-out) forwards;
      pointer-events: none;
    }}
    @keyframes rippleAnim {{
      to {{ transform: scale(3.6); opacity: 0; }}
    }}

    .toast {{
      position: fixed;
      left: 50%;
      bottom: 28px;
      transform: translate(-50%, 30px) scale(0.95);
      opacity: 0;
      pointer-events: none;
      background: #ffffff;
      color: #09090c;
      padding: 12px 20px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 700;
      box-shadow: 0 16px 36px rgba(0, 0, 0, 0.58);
      transition: opacity 240ms ease, transform 380ms var(--ease-spring);
      z-index: 95;
    }}
    .toast.show {{ opacity: 1; transform: translate(-50%, 0) scale(1); }}
  </style>
</head>
<body>
  <div class="progress-bar" id="progressBar"></div>
  <div class="aurora"></div>

  <main class="shell">
    <header class="glass-card hero reveal is-visible">
      <div class="eyebrow"><span class="dot"></span>PROFILE</div>
      <h1>{esc(PROFILE["display_name"])}</h1>
      <div class="hero-bar">
        <button class="chip active" type="button" data-filter="all">All</button>
        <button class="chip" type="button" data-filter="social">Social</button>
        <button class="chip" type="button" data-filter="gaming">Gaming</button>
        <a class="chip" href="{esc(PROFILE["instagram"]["message_url"])}" target="_blank" rel="noopener noreferrer">Message IG</a>
      </div>
    </header>

    {cards_html}
  </main>

  <div class="toast" id="toast">Copied!</div>

  <script>
    const bar = document.getElementById("progressBar");
    window.addEventListener("scroll", () => {{
      const max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.width = (max > 0 ? (window.scrollY / max) * 100 : 0).toFixed(1) + "%";
    }}, {{ passive: true }});

    const observer = new IntersectionObserver((entries) => {{
      entries.forEach((entry) => {{
        if (entry.isIntersecting) {{
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }}
      }});
    }}, {{ threshold: 0.12 }});
    document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));

    const cards = Array.from(document.querySelectorAll("[data-category]"));
    document.querySelectorAll("[data-filter]").forEach((chip) => {{
      chip.addEventListener("click", () => {{
        const f = chip.getAttribute("data-filter");
        document.querySelectorAll("[data-filter]").forEach((c) => c.classList.remove("active"));
        chip.classList.add("active");
        cards.forEach((card) => {{
          const show = f === "all" || card.getAttribute("data-category") === f;
          card.style.display = show ? "" : "none";
        }});
      }});
    }});

    function spawnRipple(btn, e) {{
      const rect = btn.getBoundingClientRect();
      const size = Math.max(rect.width, rect.height);
      const r = document.createElement("span");
      r.className = "ripple";
      r.style.width = r.style.height = size + "px";
      const x = (e.clientX || rect.left + rect.width / 2) - rect.left - size / 2;
      const y = (e.clientY || rect.top + rect.height / 2) - rect.top - size / 2;
      r.style.left = x + "px";
      r.style.top = y + "px";
      btn.appendChild(r);
      setTimeout(() => r.remove(), 650);
    }}

    const toast = document.getElementById("toast");
    let toastTimer;
    function showToast(msg) {{
      toast.textContent = msg;
      toast.classList.add("show");
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.remove("show"), 1700);
    }}

    document.querySelectorAll("[data-copy]").forEach((btn) => {{
      btn.addEventListener("click", async (e) => {{
        spawnRipple(btn, e);
        const val = btn.getAttribute("data-copy") || "";
        try {{ await navigator.clipboard.writeText(val); }}
        catch (_) {{
          const ta = document.createElement("textarea");
          ta.value = val;
          document.body.appendChild(ta);
          ta.select();
          document.execCommand("copy");
          ta.remove();
        }}
        const labelEl = btn.querySelector(".btn-label") || btn;
        const prevText = btn.dataset.origText || labelEl.textContent;
        btn.dataset.origText = prevText;
        btn.classList.add("copied");
        labelEl.textContent = "Copied ✓";
        clearTimeout(btn._copyTimer);
        btn._copyTimer = setTimeout(() => {{
          btn.classList.remove("copied");
          labelEl.textContent = prevText;
        }}, 1200);
        showToast(btn.getAttribute("data-toast") || ("Copied: " + val));
      }});
    }});
  </script>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    def _serve_file(self, file_path: Path):
        if not file_path.exists() or not file_path.is_file():
            self.send_error(404, "Not Found")
            return
        data = file_path.read_bytes()
        ctype = mimetypes.guess_type(str(file_path))[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/api/profile":
            body = json.dumps(PROFILE, indent=2).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path.startswith("/avatars/"):
            safe_name = Path(path).name
            self._serve_file(AVATARS_DIR / safe_name)
            return

        html = render_html().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(html)))
        self.end_headers()
        self.wfile.write(html)

    def log_message(self, format, *args):
        return


def main():
    AVATARS_DIR.mkdir(exist_ok=True)
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Xing Du hub running at http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
