"""Checks for static_features.py. Run:  .venv\\Scripts\\python.exe tests/test_static_features.py"""
import sys, pathlib  # the code lives in folders (see README): make them importable
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1] / d) for d in ('data_tools', 'processing', 'recognition', 'runtime', 'evaluation', 'tests', 'tools')]
import numpy as np

import static_features as sf
import normalization as nm

rng = np.random.default_rng(1)
W, H = 640, 480


def check(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        raise SystemExit(1)


def random_hand():
    """A made-up hand in stored units (x, y in 0..1 of the picture, z small)."""
    base = rng.uniform(0.3, 0.6, size=(21, 3))
    base[:, 2] = rng.uniform(-0.05, 0.05, size=21)
    base[0, 2] = 0.0
    return base


Q = nm.normalize(random_hand(), W, H)
clipQ = np.stack([nm.normalize(random_hand(), W, H) for _ in range(6)])

# 1. Shapes and names.
for name, n in (("raw63", 63), ("invariant", 28), ("invariant+orient", 29)):
    check(f"{name}: {n} numbers for one frame and for a clip",
          sf.compute(Q, name).shape == (n,) and sf.compute(clipQ, name).shape == (6, n)
          and len(sf.feature_names(name)) == n)
check("invariant+orient = invariant plus one column",
      np.allclose(sf.compute(clipQ, "invariant+orient")[:, :-1], sf.compute(clipQ, "invariant")))
check("use_z=False gives the same number of columns",
      sf.compute(clipQ, "invariant", use_z=False).shape == (6, 28))
try:
    sf.compute(Q, "pixels")
    caught = False
except ValueError:
    caught = True
check("an unknown feature set is refused", caught)

# 2. Turning the hand in the picture plane: invariant features stay, the others change.
angles = rng.uniform(-np.pi, np.pi, size=6)
turned = sf.rotate(clipQ, angles)
for use_z in (True, False):
    check(f"invariant features unchanged by rotation (use_z={use_z})",
          np.allclose(sf.compute(turned, "invariant", use_z), sf.compute(clipQ, "invariant", use_z)))
check("raw63 changes with rotation (as expected)",
      not np.allclose(sf.compute(turned, "raw63"), sf.compute(clipQ, "raw63")))
upside_down = sf.rotate(clipQ, np.pi)
check("thumb direction flips sign when the hand is turned upside down",
      np.allclose(sf.compute(upside_down)[:, -1], -sf.compute(clipQ)[:, -1]))

# 3. Position and size in the picture do not matter (through the normalisation).
raw = random_hand()
moved_and_far = raw.copy()
moved_and_far[:, :3] = raw[0] + 0.5 * (raw - raw[0]) + [0.1, -0.05, 0.0]
check("invariant features unchanged by moving the hand and halving its size",
      np.allclose(sf.compute(nm.normalize(raw, W, H)), sf.compute(nm.normalize(moved_and_far, W, H))))

# 4. Joint bend angles on a known chain.
straight = np.zeros((21, 3))
for chain in sf.CHAINS.values():
    for j, lm in enumerate(chain[1:], start=1):
        straight[lm] = [0.0, -0.3 * j, 0.0]            # every finger a straight line upwards
check("a straight finger has bend 0", np.allclose(sf.joint_bends(straight), 0, atol=1e-6))
bent = straight.copy()
bent[[7, 8]] = straight[6] + np.array([[0.3, 0, 0], [0.6, 0, 0]])   # index turns 90 degrees at the PIP
check("a right angle at the index PIP gives pi/2 there", np.isclose(sf.joint_bends(bent)[4], np.pi / 2))
check("thumb pointing straight up gives direction (0, -1)", np.allclose(sf.thumb_direction(straight), [0, -1]))

# 5. Tilt: 0 for an upright hand, positive towards picture-right; rotate() turns clockwise on screen.
check("an upright hand has tilt 0", np.isclose(sf.tilt_deg(straight), 0.0))
check("rotate(+30 deg) gives tilt +30", np.isclose(sf.tilt_deg(sf.rotate(straight, np.radians(30))), 30.0))
check("rotate back and forth is the identity", np.allclose(sf.rotate(sf.rotate(clipQ, angles), -angles), clipQ))
check("the wrist stays at the origin", np.allclose(sf.rotate(clipQ, angles)[:, 0], 0))

# 6. Rotation augmentation.
y = np.array(["fist", "thumb_up", "open_palm", "thumb_down", "point", "no_gesture"])
Qa, src = sf.augment_rotation(clipQ, y, copies=3, max_deg=60, seed=0)
check("originals come first and unchanged", np.array_equal(Qa[:6], clipQ) and np.array_equal(src[:6], np.arange(6)))
check("3 copies of each orientation-free frame, none of thumb up / down",
      len(Qa) == 6 + 3 * 4 and set(y[src[6:]].tolist()) == {"fist", "open_palm", "point", "no_gesture"})
check("each copy is a turned version of its source frame",
      np.allclose(sf.compute(Qa[6:], "invariant"), sf.compute(clipQ[src[6:]], "invariant")))
copy_tilt = sf.tilt_deg(Qa[6:]) - sf.tilt_deg(clipQ[src[6:]])
copy_tilt = (copy_tilt + 180) % 360 - 180
check("copies are turned by at most max_deg", np.all(np.abs(copy_tilt) <= 60 + 1e-6))
Qn, srcn = sf.augment_rotation(clipQ, y, copies=0)
check("copies=0 adds nothing", len(Qn) == 6 and np.array_equal(srcn, np.arange(6)))

# 7. Frames without a hand stay NaN, without warnings or crashes.
clipQ[2] = np.nan
with np.errstate(all="raise"):
    F = sf.compute(clipQ)
check("a frame without a hand gives NaN features", np.isnan(F[2]).all())
check("other frames are normal", not np.isnan(F[[0, 1, 3, 4, 5]]).any())
check("unflatten undoes flatten", np.allclose(sf.unflatten(nm.flatten(clipQ)), clipQ, equal_nan=True))

print("\nAll checks passed.")
