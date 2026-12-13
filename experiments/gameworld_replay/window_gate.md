# Freeze: 12 versus 30 seconds on one uninterrupted replay

Reuse the five seed-211/223/239/251/269 starts, fixed cyclic-arrow controller,
actionable-state alignment and GameWorld e5ddb16 from the previous A/A.
Only extend the 60-step cap to 150 steps (200 ms per step). Stop on the first
public terminal. Compare step 60 and step 150, carrying terminal scores forward
if the game has already ended. Record both endpoints and any menu/ready states.

Retain the longer window only if all 20 traces are valid within a 240-second
local wall cap and at least three games reveal additional valid native score or
progress in at least one seed, or a new natural terminal after step 60. A
numeric change during a menu screen does not qualify. Otherwise retire this
fixed-script route. No claims about agent improvement.

Reproduction from the repository root with the pinned public GameWorld checkout
served on localhost:8176. Only replace the horizon and remove the second repeat:

    sed -e 's/range(60)/range(150)/' -e 's/for arm in ("A1","A2"):/for arm in ("window",):/' experiments/gameworld_replay/seeded_aa.py > /tmp/gga-window-replay.py
    timeout 240 python /tmp/gga-window-replay.py
