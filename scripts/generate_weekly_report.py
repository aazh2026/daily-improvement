#!/usr/bin/env python3
"""
Generate weekly progress report from daily memory files.
Usage: python generate_weekly_report.py [--week YYYY-MM-DD]
"""

import os
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path
from collections import defaultdict

def get_memory_dir():
    """Get memory directory path."""
    return Path.home() / ".openclaw" / "workspace-linus" / "memory"

def get_week_dates(week_start=None):
    """Get dates for the week starting from week_start."""
    if week_start is None:
        # Default to current week (starting Monday)
        today = datetime.now()
        week_start = today - timedelta(days=today.weekday())
    else:
        week_start = datetime.strptime(week_start, "%Y-%m-%d")
    
    return [(week_start + timedelta(days=i)).strftime("%Y-%m-%d") 
            for i in range(7)]

def parse_memory_file(filepath):
    """Parse a memory file for insights and breakthroughs."""
    if not filepath.exists():
        return [], []
    
    content = filepath.read_text(encoding='utf-8')
    
    insights = []
    breakthroughs = []
    
    # Extract Daily Insights
    insight_pattern = r'### Daily Insight.*?\n\*\*Date\*\*: (.*?)\n\*\*Insight\*\*: (.*?)\n'
    for match in re.finditer(insight_pattern, content, re.DOTALL):
        insights.append({
            'date': match.group(1).strip(),
            'insight': match.group(2).strip()
        })
    
    # Extract Cognitive Breakthroughs
    breakthrough_pattern = r'### Cognitive Breakthrough.*?\n\*\*Date\*\*: (.*?)\n\*\*Limiting Belief\*\*: (.*?)\n\*\*New Belief\*\*: (.*?)\n'
    for match in re.finditer(breakthrough_pattern, content, re.DOTALL):
        breakthroughs.append({
            'date': match.group(1).strip(),
            'limiting': match.group(2).strip(),
            'new': match.group(3).strip()
        })
    
    return insights, breakthroughs

def generate_report(week_dates, memory_dir):
    """Generate weekly progress report."""
    all_insights = []
    all_breakthroughs = []
    
    for date_str in week_dates:
        filepath = memory_dir / f"{date_str}.md"
        insights, breakthroughs = parse_memory_file(filepath)
        all_insights.extend(insights)
        all_breakthroughs.extend(breakthroughs)
    
    # Build report
    report_lines = [
        f"## Weekly Progress Report - Week of {week_dates[0]}",
        "",
        f"### Key Insights ({len(all_insights)})",
        ""
    ]
    
    for i, insight in enumerate(all_insights[:10], 1):  # Limit to 10
        report_lines.append(f"{i}. **{insight['date']}**: {insight['insight']}")
    
    if len(all_insights) > 10:
        report_lines.append(f"... and {len(all_insights) - 10} more")
    
    report_lines.extend([
        "",
        f"### Cognitive Breakthroughs ({len(all_breakthroughs)})",
        ""
    ])
    
    for bt in all_breakthroughs:
        report_lines.append(f"- **From**: {bt['limiting']}")
        report_lines.append(f"  **To**: {bt['new']}")
        report_lines.append("")
    
    # Pattern analysis
    report_lines.extend([
        "### Pattern Analysis",
        "",
        f"- **Total Insights**: {len(all_insights)}",
        f"- **Breakthroughs**: {len(all_breakthroughs)}",
        f"- **Active Days**: {len([d for d in week_dates if (memory_dir / f'{d}.md').exists()])}/7",
        ""
    ])
    
    return "\n".join(report_lines)

def main():
    week_start = None
    if len(sys.argv) >= 3 and sys.argv[1] == "--week":
        week_start = sys.argv[2]
    
    week_dates = get_week_dates(week_start)
    memory_dir = get_memory_dir()
    
    report = generate_report(week_dates, memory_dir)
    print(report)

if __name__ == "__main__":
    main()
