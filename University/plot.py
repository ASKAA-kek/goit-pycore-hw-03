import os
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

os.makedirs("slide_visuals", exist_ok=True)
plt.style.use("dark_background")
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial"],
    "figure.dpi": 300,
})

CYAN = "#00D1FF"
GOLD = "#FBBF24"
CORAL = "#F43F5E"
EMERALD = "#10B981"
SLATE = "#94A3B8"
CARD = "#111827"
BORDER = "#334155"


# 1. SLIDE 5: Zoomed Constellation + Anchor & Target Zone Diagram
def make_slide_5():
  fig, ax = plt.subplots(figsize=(8, 4.5))
  rng = np.random.default_rng(7)

  # Background constellation peaks
  bg_t = rng.uniform(0.2, 4.8, 38)
  bg_f = rng.uniform(200, 3800, 38)
  ax.scatter(bg_t, bg_f, color=SLATE, alpha=0.45, s=36, zorder=2)

  # Anchor peak and target peaks inside target zone
  anchor = (1.3, 1450)
  targets = [(2.1, 2350), (2.7, 1850), (3.2, 2950), (3.5, 1150)]

  # Dashed Target Zone rectangle
  zone = patches.FancyBboxPatch(
      (1.75, 900),
      2.05,
      2350,
      boxstyle="round,pad=0.05",
      linewidth=1.8,
      linestyle="--",
      edgecolor=CYAN,
      facecolor=(0, 0.82, 1.0, 0.08),
      zorder=1,
  )
  ax.add_patch(zone)
  ax.text(
      2.78,
      3340,
      "Target Zone (dt_min to dt_max)",
      color=CYAN,
      fontsize=10,
      ha="center",
      weight="bold",
  )

  # Arrows from anchor to targets
  for idx, (t2, f2) in enumerate(targets):
    ax.annotate(
        "",
        xy=(t2, f2),
        xytext=anchor,
        arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.6, alpha=0.9),
        zorder=3,
    )
    if idx == 0:
      ax.text(
          1.62,
          2060,
          "(f1, f2, Δt)",
          color=GOLD,
          fontsize=10,
          weight="bold",
          rotation=24,
      )

  # Plot target dots and anchor dot on top
  ax.scatter(
      [p[0] for p in targets],
      [p[1] for p in targets],
      color=CYAN,
      s=85,
      zorder=4,
      label="Target Peaks (t2, f2)",
  )
  ax.scatter(
      [anchor[0]],
      [anchor[1]],
      color=GOLD,
      s=140,
      zorder=5,
      label="Anchor Peak (t1, f1)",
  )
  ax.text(
      anchor[0] - 0.1,
      anchor[1] - 320,
      "Anchor (t1, f1)",
      color=GOLD,
      fontsize=10,
      ha="center",
      weight="bold",
  )

  ax.set_title("Combinatorial Hashing: Anchor-to-Target Pairs", fontsize=13, pad=10)
  ax.set_xlabel("Time (frames / seconds)")
  ax.set_ylabel("Frequency (Hz)")
  ax.set_xlim(0.1, 4.9)
  ax.set_ylim(100, 3900)
  ax.grid(alpha=0.15)
  ax.legend(loc="lower right", frameon=False, fontsize=9)

  plt.tight_layout()
  plt.savefig("slide_visuals/slide_5_target_zone.png", transparent=True)
  plt.close()


# 2. SLIDE 6: Inverted Index Lookup Diagram
def make_slide_6():
  fig, ax = plt.subplots(figsize=(9, 4.5))
  ax.axis("off")
  ax.set_xlim(0, 10)
  ax.set_ylim(0, 5.2)

  def draw_box(x, y, w, h, title, body, edge=BORDER, title_color="white"):
    box = patches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.08",
        facecolor=CARD,
        edgecolor=edge,
        linewidth=1.8,
    )
    ax.add_patch(box)
    ax.text(
        x + w / 2,
        y + h - 0.35,
        title,
        color=title_color,
        fontsize=10.5,
        weight="bold",
        ha="center",
    )
    ax.text(
        x + w / 2,
        y + h / 2 - 0.15,
        body,
        color="#E2E8F0",
        fontsize=9.2,
        family="monospace",
        ha="center",
        va="center",
    )

  draw_box(
      0.3,
      1.1,
      2.6,
      3.0,
      "1. Query Hashes",
      "((14, 23, 8), t_q=12)\n((19, 31, 5), t_q=15)\n((22, 11, 9), t_q=19)",
      edge=GOLD,
      title_color=GOLD,
  )
  draw_box(
      3.65,
      1.1,
      2.5,
      3.0,
      "2. Inverted Index",
      "O(1) Hash Table\n\nkey = (f1, f2, Δt)\n↓\nDirect Bucket Jump",
      edge=CYAN,
      title_color=CYAN,
  )
  draw_box(
      6.9,
      1.1,
      2.8,
      3.0,
      "3. Candidate Hits",
      "(Track A, t_db=98)  ✓\n(Track C, t_db=41)\n(Track A, t_db=101) ✓",
      edge=EMERALD,
      title_color=EMERALD,
  )

  for x1, x2 in [(3.0, 3.55), (6.25, 6.8)]:
    ax.annotate(
        "",
        xy=(x2, 2.6),
        xytext=(x1, 2.6),
        arrowprops=dict(arrowstyle="->", color=CYAN, lw=2.2),
    )

  ax.text(
      5.0,
      4.75,
      "Sub-Second Lookup via Inverted Index",
      fontsize=13,
      weight="bold",
      ha="center",
  )
  plt.tight_layout()
  plt.savefig("slide_visuals/slide_6_inverted_index.png", transparent=True)
  plt.close()


# 3. SLIDE 9: SNR Robustness Curve
def make_slide_9():
  fig, ax = plt.subplots(figsize=(7.5, 4.2))
  snr_db = np.array([20, 15, 10, 5, 0, -3, -6])
  top1_acc = np.array([99.5, 99.0, 97.5, 93.0, 82.0, 61.0, 34.0])

  ax.plot(snr_db, top1_acc, color=CYAN, marker="o", linewidth=2.5, markersize=7)
  ax.axvspan(-6, 0, color=CORAL, alpha=0.12, label="Heavy Noise Breakdown Zone")
  ax.axhline(90, color=SLATE, linestyle="--", linewidth=1, alpha=0.6)

  ax.set_title("Illustrative Top-1 Recognition Accuracy vs. Noise (SNR)", fontsize=12.5)
  ax.set_xlabel("Signal-to-Noise Ratio — SNR (dB)  [Cleaner  →  Noisier]")
  ax.set_ylabel("Top-1 Match Accuracy (%)")
  ax.set_xlim(21, -7)
  ax.set_ylim(0, 105)
  ax.grid(alpha=0.18)
  ax.legend(loc="lower left", frameon=False, fontsize=9.5)

  plt.tight_layout()
  plt.savefig("slide_visuals/slide_9_snr_curve.png", transparent=True)
  plt.close()


# 4. SLIDE 10: End-to-End 5-Stage Pipeline Diagram
def make_slide_10():
  fig, ax = plt.subplots(figsize=(10, 3.0))
  ax.axis("off")
  ax.set_xlim(0, 10.5)
  ax.set_ylim(0, 3.0)

  stages = [
      ("1. Audio", "1D Waveform\nNoisy Snippet", SLATE),
      ("2. STFT", "2D Spectrogram\nTime × Freq", CYAN),
      ("3. Peaks", "Constellation\nLocal Maxima", GOLD),
      ("4. Hashes", "(f1, f2, Δt)\nShift-Invariant", EMERALD),
      ("5. Match", "t_db − t_q\nOffset Spike", CORAL),
  ]

  for idx, (title, sub, color) in enumerate(stages):
    x = 0.25 + idx * 2.05
    box = patches.FancyBboxPatch(
        (x, 0.55),
        1.65,
        1.75,
        boxstyle="round,pad=0.08",
        facecolor=CARD,
        edgecolor=color,
        linewidth=2.0,
    )
    ax.add_patch(box)
    ax.text(x + 0.825, 1.88, title, color=color, fontsize=10.5, weight="bold", ha="center")
    ax.text(x + 0.825, 1.15, sub, color="#E2E8F0", fontsize=8.8, ha="center", va="center")
    if idx < len(stages) - 1:
      ax.annotate(
          "",
          xy=(x + 1.98, 1.42),
          xytext=(x + 1.72, 1.42),
          arrowprops=dict(arrowstyle="->", color="white", lw=1.8),
      )

  plt.tight_layout()
  plt.savefig("slide_visuals/slide_10_pipeline.png", transparent=True)
  plt.close()


if __name__ == "__main__":
  make_slide_5()
  make_slide_6()
  make_slide_9()
  make_slide_10()
  print("Saved slide_5_target_zone.png, slide_6_inverted_index.png, slide_9_snr_curve.png, slide_10_pipeline.png")