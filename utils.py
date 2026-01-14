from datetime import datetime, timezone

def ago(ts):
    dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    delta = datetime.now(timezone.utc) - dt

    days = delta.days
    hours = delta.seconds // 3600

    if days > 0:
        return f"{days} days ago"
    return f"{hours} hours ago"


def verdict(release, action):
    if not release and action:
        return "No releases found, nightly recommended"

    if release and action:
        r = datetime.fromisoformat(release["published"].replace("Z", "+00:00"))
        a = datetime.fromisoformat(action.replace("Z", "+00:00"))
        if a > r:
            return "Actions are newer than release (nightly recommended)"

    if release:
        return "Release is up to date"

    return "No data available"


def print_status(s):
    print(f"\nRepo: {s['owner']}/{s['repo']}\n")

    if s["release"]:
        print("Last release:")
        print(f"  {s['release']['tag']} ({ago(s['release']['published'])})\n")
    else:
        print("Last release:")
        print("  none\n")

    if s["action"]:
        print("Last successful action:")
        print(f"  {ago(s['action'])}\n")
    else:
        print("Last successful action:")
        print("  none\n")

    print("Status:")
    print(f"  {verdict(s['release'], s['action'])}")
