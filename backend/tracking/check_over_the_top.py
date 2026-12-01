import json

from app.main import UPLOAD_DIR
from app.over_the_top import downswing_gap, split_swing, swing_result

for json_path in sorted(UPLOAD_DIR.glob("*.json")):
    path = json.loads(json_path.read_text())
    parts = split_swing(path)
    gap = downswing_gap(path)

    print(json_path.stem)
    if parts is None:
        print("  Couldn't split the swing")
    else:
        # Times in seconds, so they can be checked against the video
        print("  Top of backswing:", path[parts["top"]]["time"])
        print("  Downswing starts:", path[parts["downswing_start"]]["time"])
        print("  Impact:", path[parts["impact"]]["time"])
    print("  Result:", swing_result(gap), gap)