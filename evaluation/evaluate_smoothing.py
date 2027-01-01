"""Compare the 1-euro filter with the lecture filters on recorded clips (experiment E2) and tune it.

    .venv\\Scripts\\python.exe evaluation/evaluate_smoothing.py

Metrics (all on recorded landmarks, the same clips with and without the filter):
  jitter       RMS of the landmark noise on still-hand clips, in hand sizes. The noise is
               the difference between each landmark and its 5-frame moving average.
  speed noise  95th percentile of the palm-centre speed on still-hand clips, in hand sizes
               per second. This is the number the segmentation threshold (4.5) has to stay
               above, so lowering it makes motion detection easier.
  delay        how much later the movement appears in the smoothed clip, in milliseconds,
               measured on swipe clips as the shift of the time centre of the palm-centre
               speed. This is the lag the filter adds.
  amplitude    peak-to-peak palm-centre x of the smoothed clip divided by the raw one on
               swipe clips; below 1 means the filter flattens the movement.

Comparison: the 1-euro filter against the average of 3 and of 5 frames, the median of 5 frames and
a low-pass filter at 1 and at 4 Hz, for near and for far clips of all users. All six use past frames
only, as the live system must. Clips with a validator ERROR are left out, and so are static clips in
which the hand moved (WARNING "hand not still"). Averages and the median count frames, so their delay
in milliseconds depends on the frame rate of the clip (15 to 30 fps). The delay of this comparison is
the best-fitting time shift of the palm x position (shift_delay); the time centre of the speed gave
negative delays on noisy far clips. The tuning table below still uses the time centre. The jitter metric measures the
distance to a centred 5-frame average, which favours averaging filters; the speed noise does not
use that reference. docs/figures/fig_fourier.png shows the spectrum of the still hands.

Tuning order from the 1-euro paper: beta = 0 and f_cmin first (jitter), then beta (lag).
The tuning table and the choice below are PROVISIONAL: pilot clips of one person only (user u99). Repeat it on
the training users before using the numbers in the report.
"""
import sys, pathlib  # the code lives in folders (see README): make them importable
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1] / d) for d in ('data_tools', 'processing', 'recognition', 'runtime', 'evaluation', 'tests', 'tools')]
import numpy as np

import landmark_features as lf
import landmark_smoothing as ls
import validate_dataset as vd
import view_clip

PALM = [0, 5, 9, 13, 17]
STILL = [("u99/fist.json"), ("u99/open_palm.json"), ("u99/thumb_up.json")]
SWIPE = [("u99/swipe_left.json"), ("u99/swipe_right.json")]
W, H = lf.DEFAULT_SIZE
FIGURE = pathlib.Path(__file__).resolve().parents[1] / "docs" / "figures" / "fig_fourier.png"


def trailing(func, n):
    """Filter that applies func (mean or median) to the last n frames, using past frames only."""
    def run(lm, t, meta):
        return np.stack([func(lm[max(0, i - n + 1):i + 1], axis=0) for i in range(len(lm))])
    return run


def low_pass(f_cut):
    """Fixed first-order low-pass filter: the 1-euro filter with beta = 0."""
    return lambda lm, t, meta: smoothed(lm, t, meta, f_cut, 0.0)


FILTERS = [
    ("average of 3", trailing(np.mean, 3)),
    ("average of 5", trailing(np.mean, 5)),
    ("median of 5", trailing(np.median, 5)),
    ("low-pass 1 Hz", low_pass(1.0)),
    ("low-pass 4 Hz", low_pass(4.0)),
    ("1 euro", lambda lm, t, meta: smoothed(lm, t, meta, ls.F_CMIN, ls.BETA)),
]


def clips(files):
    for f in files:
        for k in range(1, len(view_clip.read_file(f)["clips"]) + 1):
            lm, t, meta = view_clip.load_clip(f, k)
            yield f, k, lm.astype(np.float64), t.astype(np.float64), meta


def smoothed(lm, t, meta, f_cmin, beta):
    w, h = meta.get("image_width"), meta.get("image_height")
    return ls.smooth_clip(lm, t, w, h, f_cmin=f_cmin, beta=beta)


def jitter(lm, meta, win=5):
    w, h = meta.get("image_width"), meta.get("image_height")
    px = lf.to_pixel_units(lm, w, h)
    s = np.nanmedian(lf.hand_size(lm, w, h))
    kern = np.ones(win) / win
    res = []
    for li in range(21):
        for c in (0, 1):
            x = px[:, li, c]
            ma = np.convolve(x, kern, mode="valid")
            res.append(x[win // 2:win // 2 + len(ma)] - ma)
    return float(np.sqrt(np.mean(np.concatenate(res) ** 2)) / s)


def palm_speed(lm, t, meta):
    w, h = meta.get("image_width"), meta.get("image_height")
    px = lf.to_pixel_units(lm, w, h)
    s = np.nanmedian(lf.hand_size(lm, w, h))
    c = np.nanmean(px[:, PALM, :2], axis=1)
    v = np.linalg.norm(np.diff(c, axis=0), axis=1) / np.diff(t) / s
    return v, (t[1:] + t[:-1]) / 2


def palm_x(lm, meta):
    w, h = meta.get("image_width"), meta.get("image_height")
    px = lf.to_pixel_units(lm, w, h)
    return np.nanmean(px[:, PALM, 0], axis=1) / np.nanmedian(lf.hand_size(lm, w, h))


def time_centre(v, tm):
    return float(np.sum(tm * v) / np.sum(v))


def evaluate(f_cmin, beta, raw):
    jr, sr, dl, am = [], [], [], []
    for (f, k, lm, t, meta), (rj, rsp) in zip(raw["still"], raw["still_stats"]):
        sm = smoothed(lm, t, meta, f_cmin, beta)
        jr.append(jitter(sm, meta) / rj)
        sr.append(palm_speed(sm, t, meta)[0])
    for (f, k, lm, t, meta), (rc, rx) in zip(raw["swipe"], raw["swipe_stats"]):
        sm = smoothed(lm, t, meta, f_cmin, beta)
        v, tm = palm_speed(sm, t, meta)
        dl.append((time_centre(v, tm) - rc) * 1000.0)
        am.append(np.ptp(palm_x(sm, meta)) / rx)
    speed_ratio = np.percentile(np.concatenate(sr), 95) / raw["speed_p95"]
    return (1 - np.median(jr)) * 100, (1 - speed_ratio) * 100, float(np.mean(dl)), float(np.mean(am))


def shift_delay(t, raw, out):
    """Delay of out behind raw in ms: the time shift of raw that fits out best (with gain and offset).

    Unlike the time centre of the speed, this is not pulled around by the noise of the raw signal.
    Frames without a hand (NaN) are left out; raw is interpolated across such a gap.
    """
    seen = ~(np.isnan(raw) | np.isnan(out))
    t, raw, out = t[seen], raw[seen], out[seen]
    keep = t >= t[0] + 0.3                                       # every shifted time has raw data
    best = None
    for d in np.arange(-100, 301) / 1000.0:
        A = np.column_stack([np.interp(t[keep] - d, t, raw), np.ones(int(keep.sum()))])
        error = float(np.sum((A @ np.linalg.lstsq(A, out[keep], rcond=None)[0] - out[keep]) ** 2))
        if best is None or error < best[0]:
            best = (error, d)
    return best[1] * 1000.0


def extent(x):
    """Peak to peak of the frames with a hand."""
    return np.nanmax(x) - np.nanmin(x)


def measure(filt, still, swipe):
    """(jitter drop %, speed noise drop %, delay ms, amplitude) of one filter; NaN without clips."""
    jr, raw_speed, speed, delay, amp = [], [], [], [], []
    for f, k, lm, t, meta in still:
        sm = filt(lm, t, meta)
        jr.append(jitter(sm, meta) / jitter(lm, meta))
        raw_speed.append(palm_speed(lm, t, meta)[0])
        speed.append(palm_speed(sm, t, meta)[0])
    for f, k, lm, t, meta in swipe:
        sm = filt(lm, t, meta)
        delay.append(shift_delay(t, palm_x(lm, meta), palm_x(sm, meta)))
        amp.append(extent(palm_x(sm, meta)) / extent(palm_x(lm, meta)))
    nan = float("nan")
    jit = (1 - np.median(jr)) * 100 if still else nan
    spd = (1 - np.percentile(np.concatenate(speed), 95) / np.percentile(np.concatenate(raw_speed), 95)) * 100 if still else nan
    return jit, spd, float(np.mean(delay)) if swipe else nan, float(np.mean(amp)) if swipe else nan


def all_clips():
    """Clips of all users by (distance, "still" or "swipe"), without errors and moving static clips."""
    issues, _ = vd.validate(vd.DATA_DIR)
    bad = vd.bad_clips(issues)
    moved = {where for level, where, msg in issues if msg.startswith("hand not still")}
    groups = {(d, kind): [] for d in ("near", "far") for kind in ("still", "swipe")}
    for clip in clips(view_clip.list_files()):
        f, k, lm, t, meta = clip
        gesture = meta["gesture"]
        if (f, k) in bad or (f, None) in bad or gesture == "no_gesture":
            continue
        kind = "swipe" if gesture.startswith("swipe") else "still"
        if kind == "still" and f"{f} clip {k}" in moved:
            continue
        groups[meta["distance"], kind].append(clip)
    return groups


def compare(groups):
    for distance in ("near", "far"):
        still, swipe = groups[distance, "still"], groups[distance, "swipe"]
        users = lambda part: ", ".join(sorted({c[4]["user"] for c in part}))
        print(f"{distance.upper()} clips: {len(still)} still ({users(still)}); {len(swipe)} swipe ({users(swipe)})")
        print("filter          | jitter -%  speed noise -%  delay ms  amplitude")
        for name, filt in FILTERS:
            j, s, d, a = measure(filt, still, swipe)
            print(f"{name:<15} | {j:>9.1f} {s:>14.1f} {d:>9.1f} {a:>10.3f}")
        print()


def spectrum(lm, t, meta, grid):
    """Mean amplitude spectrum of the landmark x and y of a still hand, in hand sizes, on grid (Hz)."""
    w, h = meta.get("image_width"), meta.get("image_height")
    px = lf.to_pixel_units(lm, w, h)[:, :, :2] / np.nanmedian(lf.hand_size(lm, w, h))
    x = px.reshape(len(px), -1)
    line = np.polynomial.polynomial.polyfit(t, x, 1)           # remove position and slow drift
    x = x - np.polynomial.polynomial.polyval(t, line).T
    window = np.hanning(len(x))
    amp = 2 * np.abs(np.fft.rfft(x * window[:, None], axis=0)) / window.sum()
    freq = np.fft.rfftfreq(len(x), float(np.median(np.diff(t))))
    return np.interp(grid, freq, amp.mean(axis=1))


def fourier_figure(groups, path=FIGURE):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    grid = np.linspace(0.5, 7.0, 66)                            # below half of the slowest frame rate
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.4), sharey=True)
    for ax, distance in zip(axes, ("near", "far")):
        still = groups[distance, "still"]
        for name, filt in [("no filter", lambda lm, t, meta: lm)] + FILTERS:
            mean = np.mean([spectrum(filt(lm, t, meta), t, meta, grid) for f, k, lm, t, meta in still], axis=0)
            ax.semilogy(grid, mean, label=name, lw=2 if name in ("no filter", "1 euro") else 1,
                        color="black" if name == "no filter" else None)
        ax.set_title(f"{distance} ({len(still)} still clips)")
        ax.set_xlabel("frequency (Hz)")
        ax.grid(alpha=0.3)
    axes[0].set_ylabel("amplitude (hand sizes)")
    axes[1].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def main():
    groups = all_clips()
    print("Comparison of six filters, all users\n")
    compare(groups)
    fourier_figure(groups)
    print(f"Fourier picture: {FIGURE.relative_to(FIGURE.parents[2]).as_posix()}\n")
    print("Tuning of the 1-euro filter on the pilot person")
    still = list(clips(STILL))
    swipe = list(clips(SWIPE))
    raw = {"still": still, "swipe": swipe}
    raw["still_stats"] = [(jitter(lm, meta), None) for f, k, lm, t, meta in still]
    speeds = [palm_speed(lm, t, meta)[0] for f, k, lm, t, meta in still]
    raw["speed_p95"] = float(np.percentile(np.concatenate(speeds), 95))
    raw["swipe_stats"] = []
    for f, k, lm, t, meta in swipe:
        v, tm = palm_speed(lm, t, meta)
        raw["swipe_stats"].append((time_centre(v, tm), np.ptp(palm_x(lm, meta))))

    print(f"Still clips: {len(still)} (fist, open palm, thumb up); swipe clips: {len(swipe)} (left, right); user u99")
    print(f"Without the filter: median jitter {np.median([s[0] for s in raw['still_stats']]):.4f} hand sizes, "
          f"speed noise (95th percentile) {raw['speed_p95']:.3f} hand sizes/s\n")
    print("f_cmin   beta | jitter -%  speed noise -%  delay ms  amplitude")
    rows = []
    for f_cmin in (0.5, 1.0, 2.0, 3.0, 5.0):
        for beta in (0.0, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.3):
            j, s, d, a = evaluate(f_cmin, beta, raw)
            rows.append((f_cmin, beta, j, s, d, a))
            print(f"{f_cmin:>5.1f} {beta:>7.3f} | {j:>9.1f} {s:>14.1f} {d:>9.1f} {a:>10.3f}")

    # Provisional choice: the largest drop in speed noise with at most 30 ms delay
    # (about half a frame at 20 frames per second) and at most 3 percent flattening.
    ok = [r for r in rows if r[4] <= 30.0 and r[5] >= 0.97]
    print("\nChoice rule: delay <= 30 ms and amplitude >= 0.97, then the largest drop in speed noise.")
    if ok:
        best = max(ok, key=lambda r: r[3])
        print(f"Provisional choice: f_cmin = {best[0]}, beta = {best[1]}  ->  jitter -{best[2]:.1f} %, "
              f"speed noise -{best[3]:.1f} %, delay {best[4]:.1f} ms, amplitude {best[5]:.3f}")
    else:
        print("No setting met the rule.")


if __name__ == "__main__":
    main()
