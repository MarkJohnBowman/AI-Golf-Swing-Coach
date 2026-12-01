def find_top(path: list[dict]) -> int:
    """Find the top of the backswing: the point where the club head is highest."""
    # y counts down from the top of the video, so the highest point has the smallest y
    top = 0
    for i in range(len(path)):
        if path[i]["y"] < path[top]["y"]:
            top = i
    return top


def find_impact(path: list[dict]) -> int | None:
    """Find impact: the first time the club comes back down to the ball after going up."""
    address_y = path[0]["y"]
    highest_y = min(point["y"] for point in path)
    halfway = (address_y + highest_y) / 2
    # Close enough to the ball: within 10% of the swing height
    near_ball = address_y - (address_y - highest_y) * 0.1

    gone_up = False
    for i in range(len(path)):
        if path[i]["y"] < halfway:
            gone_up = True
        elif gone_up and path[i]["y"] >= near_ball:
            return i
    return None


def find_downswing_start(path: list[dict], impact: int) -> int:
    """Find where the downswing starts: go back from impact until the club stops rising."""
    start = impact
    # Walking back from impact, the club keeps getting higher until the start of the downswing
    while start > 0 and path[start - 1]["y"] <= path[start]["y"]:
        start = start - 1
    return start


def split_swing(path: list[dict]) -> dict | None:
    """Find the top of the backswing, the start of the downswing and impact."""
    if len(path) < 3:
        return None

    impact = find_impact(path)
    if impact is None:
        return None

    # Only look for the top before impact, so a high finish isn't counted
    top = find_top(path[:impact])
    downswing_start = find_downswing_start(path, impact)

    return {"top": top, "downswing_start": downswing_start, "impact": impact}


def downswing_gap(path: list[dict]) -> float | None:
    """How far the downswing is above (+) or below (-) the backswing, as a % of the swing height."""
    parts = split_swing(path)
    if parts is None:
        return None

    address = path[0]
    top = path[parts["top"]]
    backswing = path[: parts["top"] + 1]
    downswing = path[parts["downswing_start"] : parts["impact"] + 1]

    swing_height = address["y"] - top["y"]
    if swing_height <= 0:
        return None

    # The ball side of the swing counts as "above" the backswing.
    # This works for right and left-handed golfers.
    if address["x"] > top["x"]:
        outside = 1
    else:
        outside = -1

    # Only look at the first half of the downswing, where coming over the top shows
    halfway = top["y"] + swing_height / 2

    gaps = []
    for point in downswing:
        if point["y"] > halfway:
            break
        # The backswing point at the same height as this downswing point
        match = min(backswing, key=lambda p: abs(p["y"] - point["y"]))
        gaps.append((point["x"] - match["x"]) * outside)

    if len(gaps) == 0:
        return None

    average_gap = sum(gaps) / len(gaps)
    return round(average_gap / swing_height * 100, 1)


# Starting cut-off points from the research (8.3)
SHALLOW_BELOW = -5
OVER_THE_TOP_ABOVE = 5


def swing_result(gap: float | None) -> str:
    """Sort a swing into shallow, neutral or over the top."""
    if gap is None:
        return "Not enough of the swing to measure"
    if gap > OVER_THE_TOP_ABOVE:
        return "Over the top"
    if gap < SHALLOW_BELOW:
        return "Shallow"
    return "Neutral"