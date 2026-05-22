#!/usr/bin/env python3
"""gitpulse — git productivity CLI. Free: basic stats. Pro: team + export."""
import subprocess, sys, os, json
from collections import defaultdict
from datetime import datetime, timezone

VERSION = "0.1.0"
ETH_ADDR = "0xCCB45f967133BfA2a15300dFB9f11b838c717Aa7"
SOL_ADDR = "5au1npXjnAJzAaUZPJjocmguvKfeQAqZDcj1L2uW8b1a"

LICENSE_CHECK_FILE = os.path.expanduser("~/.gitpulse_pro")

def is_pro():
    return os.path.exists(LICENSE_CHECK_FILE)

def run_git(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True, stderr=subprocess.DEVNULL).strip()
    except subprocess.CalledProcessError:
        return ""

def commits_by_author(repo_path, days=30):
    os.chdir(repo_path)
    since = "--since='{} days ago'".format(days)
    out = run_git("git log --format='%an' " + since)
    if not out:
        return {}
    counts = defaultdict(int)
    for line in out.splitlines():
        counts[line] += 1
    return dict(sorted(counts.items(), key=lambda x: -x[1]))

def commit_sparkline(repo_path, days=30):
    os.chdir(repo_path)
    since = '--since="{} days ago"'.format(days)
    out = run_git("git log --format='%ad' --date=short " + since)
    if not out:
        return ""
    daily = defaultdict(int)
    for line in out.splitlines():
        daily[line] += 1
    chars = "\u2581\u2582\u2583\u2584\u2585\u2586\u2587\u2588"
    max_v = max(daily.values()) if daily else 1
    return "".join(chars[min(int(v/max_v*7), 7)] for v in daily.values())

def loc_stats(repo_path):
    os.chdir(repo_path)
    out = run_git("git ls-files | xargs wc -l 2>/dev/null | tail -1")
    return out.split()[0] if out else "N/A"

def team_summary(repo_path, days=30):
    """Pro feature: richer team stats."""
    if not is_pro():
        return None
    os.chdir(repo_path)
    since = "--since='{} days ago'".format(days)
    out = run_git("git log --format='%an' " + since)
    if not out:
        return {}
    lines = out.splitlines()
    total = len(lines)
    counts = defaultdict(int)
    for author in lines:
        counts[author] += 1
    return {k: {"commits": v, "pct": round(v/total*100, 1)} for k, v in sorted(counts.items(), key=lambda x: -x[1])}

def export_csv(commits, path):
    if not is_pro():
        return None
    with open(path, 'w') as f:
        f.write("author,commits\n")
        for author, count in commits.items():
            f.write(f"{author},{count}\n")
    return path

def main():
    args = sys.argv[1:]

    if "--pro" in args:
        print("\u2554" + "\u2550"*42 + "\u2557")
        print("\u2551        gitpulse PRO \u2014 $5 one-time    \u2551")
        print("\u255f" + "\u2550"*42 + "\u2562")
        print("\u2551 ETH: " + ETH_ADDR + " \u2551")
        print("\u2551 SOL: " + SOL_ADDR + "     \u2551")
        print("\u255f" + "\u2550"*42 + "\u2562")
        print("\u2551 After payment, run:                 \u2551")
        print("\u2551   gitpulse --activate <tx-hash>      \u2551")
        print("\u255a" + "\u2550"*42 + "\u255d")
        return

    if "--help" in args or "-h" in args:
        print("gitpulse v{} \u2014 your repo's heartbeat".format(VERSION))
        print("")
        print("USAGE: gitpulse [OPTIONS] [REPO_PATH]")
        print("  (default: current directory)")
        print("")
        print("OPTIONS:")
        print("  --help, -h      This message")
        print("  --pro            Show pro upgrade info")
        print("  --activate TX    Activate pro license")
        print("  --days N         Days of history (default 30)")
        print("  --csv FILE       Export to CSV (pro only)")
        print("  --json           Machine-readable output")
        print("  --version        Show version")
        if is_pro():
            print("")
            print("\u2705 PRO license active!")
        return

    if "--version" in args:
        print("gitpulse v" + VERSION)
        return

    if "--activate" in args:
        idx = args.index("--activate")
        if idx + 1 < len(args):
            tx = args[idx + 1]
            os.makedirs(os.path.dirname(LICENSE_CHECK_FILE), exist_ok=True)
            with open(LICENSE_CHECK_FILE, 'w') as f:
                f.write("activated {}\ntx: {}".format(datetime.now(timezone.utc).isoformat(), tx))
            print("\u2705 gitpulse PRO activated! Thanks for your support.")
        else:
            print("Usage: gitpulse --activate <tx-hash>")
        return

    repo = "."
    for a in args:
        if not a.startswith("-") and os.path.isdir(a):
            repo = a
            break

    days = 30
    if "--days" in args:
        idx = args.index("--days")
        if idx + 1 < len(args):
            days = int(args[idx + 1])

    if not os.path.exists(os.path.join(repo, ".git")):
        print("\u274c Not a git repository.")
        sys.exit(1)

    commits = commits_by_author(repo, days)
    total = sum(commits.values())
    loc = loc_stats(repo)
    spark = commit_sparkline(repo, days)

    if "--csv" in args:
        if not is_pro():
            print("\u274c CSV export requires PRO. Run: gitpulse --pro")
            sys.exit(1)
        idx = args.index("--csv")
        path = args[idx + 1] if idx + 1 < len(args) else "gitpulse_export.csv"
        export_csv(commits, path)
        print("\u2705 Exported to " + path)
        return

    if "--json" in args:
        out = {
            "repo": os.path.abspath(repo),
            "days": days,
            "total_commits": total,
            "lines_of_code": loc,
            "authors": len(commits),
            "pro": is_pro(),
            "commits": commits
        }
        if is_pro():
            out["team"] = team_summary(repo, days)
        print(json.dumps(out, indent=2))
        return

    # Pretty output
    print("\u250c\u2500 gitpulse \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510")
    print("\u2502 Repo: {}".format(os.path.basename(os.path.abspath(repo))))
    print("\u2502 Days: {}  \u2502  Commits: {}  \u2502  LOC: {}".format(days, total, loc))
    print("\u2502 Activity: {}".format(spark))
    print("\u250c\u2500 Authors \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2510")
    for i, (author, count) in enumerate(commits.items()):
        bar = "\u2588" * min(count, 40)
        print("\u2502 {:>2}. {:<20} {} {}".format(i+1, author, bar, count))
    print("\u2514" + "\u2500"*42 + "\u2518")

    if not is_pro():
        print("\n\U0001f4a1 Upgrade to PRO for team stats + CSV export:")
        print("   gitpulse --pro")

if __name__ == "__main__":
    main()
