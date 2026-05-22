#!/usr/bin/env python3
"""gitpulse — git productivity CLI. Free tier, $5 pro for team stats & export."""
import subprocess, sys, os, re
from collections import defaultdict

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

def get_repos():
    repos = []
    for base in [os.path.expanduser("~"), os.path.expanduser("~/projects"), os.path.expanduser("~/work")]:
        if not os.path.exists(base): continue
        for root, dirs, files in os.walk(base):
            if '.git' in dirs:
                repos.append(root)
            if len(repos) > 30: break
    return repos[:20]

def repo_stats(repo_path):
    os.chdir(repo_path)
    stats = {"repo": os.path.basename(repo_path), "path": repo_path}
    r = run("git rev-list --count HEAD 2>/dev/null")
    stats["commits"] = int(r.stdout.strip()) if r.stdout.strip() else 0
    r = run("git log -1 --format=%at 2>/dev/null")
    stats["last_commit"] = "never" if not r.stdout.strip() else __import__('datetime').datetime.fromtimestamp(int(r.stdout.strip())).strftime("%Y-%m-%d")
    r = run("git branch 2>/dev/null")
    stats["branches"] = len([b for b in r.stdout.strip().split('\n') if b.strip()])
    r = run("git status --porcelain 2>/dev/null")
    stats["dirty"] = len([l for l in r.stdout.strip().split('\n') if l])
    return stats

def overall_stats(repos):
    total = {"commits": 0, "repos": len(repos), "dirty": 0}
    for r in repos:
        s = repo_stats(r)
        total["commits"] += s["commits"]
        total["dirty"] += s["dirty"]
    return total

def ascii_chart(data, width=30):
    if not data or max(data) == 0: return ""
    chars = "▁▂▃▄▅▆▇█"
    return ''.join(chars[min(int((v/max(data))*(len(chars)-1)), len(chars)-1)] for v in data)

def main():
    if len(sys.argv) > 1:
        if sys.argv[1] == "--pro":
            print("💰 gitpulse Pro — $5 (one-time, not subscription)")
            print()
            print("   Pay with crypto (pick one):")
            print("   • ETH/Arbitrum: 0xCCB45f967133BfA2a15300dFB9f11b838c717Aa7")
            print("   • Solana:        5au1npXjnAJzAaUZPJjocmguvKfeQAqZDcj1L2uW8b1a")
            print()
            print("   Include your email in the memo for your access key.")
            print("   Unlocks: team dash, CSV export, weekly digest, priority support.")
            return
    
    print("⚡ gitpulse — Your Git Productivity Pulse")
    print("   gitpulse --pro to unlock team stats & export\n")
    repos = get_repos()
    if not repos:
        print("No repos found. Run from a directory with git repos.")
        return
    o = overall_stats(repos)
    print(f"📊 {o['repos']} repos | {o['commits']} commits | {o['dirty']} dirty trees")
    repo_data = [(repo_stats(r)["commits"], os.path.basename(r)) for r in repos]
    repo_data.sort(reverse=True)
    for commits, name in repo_data[:5]:
        bar = "█" * min(commits // 50, 25) if commits > 0 else ""
        print(f"   {name:<25} {commits:>5}  {bar}")
    spark_data = [c for c, _ in repo_data[:10]]
    if len(spark_data) < 2: spark_data = spark_data * 2
    print(f"\n📈 Activity: {ascii_chart(spark_data)}")
    print(f"\n💎 gitpulse --pro  |  $5 one-time  |  crypto accepted")

if __name__ == "__main__":
    main()
