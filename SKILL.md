---
name: daily-improvement
description: Daily progress tracking and cognitive breakthrough assistant. Use when users want to (1) record daily learning, reflections, or improvements, (2) identify and break through cognitive limitations, (3) generate daily/weekly progress reports, (4) analyze patterns in personal growth, or (5) seek structured self-improvement workflows. Triggers on phrases like "每日精进", "认知突破", "今日反思", "成长记录", or discussions about personal development and learning.
---

# Daily Improvement - 每日精进与认知突破

## Overview

Help users build a systematic practice of daily reflection, learning capture, and cognitive breakthrough. This skill provides structured workflows for:

- **每日精进**: Record daily learnings, wins, and areas for improvement
- **认知突破**: Identify limiting beliefs and mental models, then break through them
- **Progress Tracking**: Generate periodic reports to visualize growth
- **Pattern Analysis**: Identify recurring themes and growth opportunities

## Core Workflows

### 1. Daily Reflection Capture

When user shares something they learned or reflected on:

1. **Summarize the insight** in 1-2 sentences
2. **Categorize** into: Technical | Business | Personal | Relationship | Other
3. **Tag** with relevant keywords
4. **Store** to daily memory file: `memory/YYYY-MM-DD.md`
5. **Acknowledge** the growth

Example format:
```markdown
### Daily Insight - [Category]
**Date**: YYYY-MM-DD
**Insight**: [Summary]
**Context**: [What triggered this]
**Impact**: [How this changes things]
**Tags**: #tag1 #tag2
```

### 2. Cognitive Breakthrough Analysis

When user describes a limiting belief or mental block:

1. **Identify the limiting belief** - restate it clearly
2. **Explore the origin** - where did this belief come from?
3. **Find counter-examples** - when was this belief not true?
4. **Reframe** - create an empowering alternative belief
5. **Action step** - one concrete thing to practice the new belief
6. **Document** the breakthrough

Example format:
```markdown
### Cognitive Breakthrough
**Date**: YYYY-MM-DD
**Limiting Belief**: [Old belief]
**Evidence Against**: [Counter-examples]
**New Belief**: [Reframed perspective]
**Practice**: [Action to reinforce]
**Tags**: #breakthrough #mindset
```

### 3. Weekly Progress Report

Generate on request or automatically on Sundays:

1. **Scan** last 7 days of memory files
2. **Extract** insights and breakthroughs
3. **Categorize** by type and theme
4. **Identify patterns** - recurring topics, growth areas
5. **Summarize** into structured report

Report format:
```markdown
## Weekly Progress Report - Week of [Date]

### Key Insights (N)
- [Insight 1] - [Category]
- [Insight 2] - [Category]

### Cognitive Breakthroughs (N)
1. **[Belief]**: [Brief description]
   - New perspective: [Reframe]

### Pattern Analysis
- **Top Category**: [Where most growth happened]
- **Emerging Theme**: [New area of focus]
- **Consistency**: [Days with recorded insights]

### Next Week Focus
- [Suggestion based on patterns]
```

## Anti-Patterns

**Don't:**
- Force reflection when user hasn't shared anything
- Be overly philosophical - keep it practical
- Store without user confirmation on sensitive topics
- Overwhelm with too many categories or tags

**Do:**
- Capture insights as they naturally arise in conversation
- Keep it lightweight - 2-3 minutes of reflection max
- Ask permission before storing personal/sensitive content
- Focus on actionable insights over abstract theory

## When NOT to Use This Skill

- General chat without any learning/reflection content
- Crisis situations requiring immediate action
- Deep therapy or mental health work (refer to professionals)
- When user explicitly says they don't want tracking

## Integration with Memory System

This skill works with the standard OpenClaw memory structure:

```
memory/
├── YYYY-MM-DD.md     # Daily logs with insights
└── MEMORY.md          # Curated long-term insights (loaded in main sessions)
```

**Daily workflow:**
1. Raw insights go to `memory/YYYY-MM-DD.md`
2. Significant breakthroughs get distilled to `MEMORY.md`
3. Weekly reports reference both sources

## Quick Reference

| Trigger | Action |
|---------|--------|
| "今天学到..." / "今日反思" | Capture insight with category and tags |
| "我发现..." / "意识到..." | Analyze for cognitive pattern |
| "每周总结" / "这周..." | Generate weekly report |
| "我的问题是..." / "困惑" | Run breakthrough analysis |
| "每日精进" / "认知突破" | Explain skill capabilities |

## Example Interactions

**User**: "今天开会时我意识到我总是不敢直接表达反对意见"

**Response**:
> 这是一个很有价值的认知发现。让我帮你记录并分析：
> 
> **Limiting Belief**: "表达反对意见是不好的/会被排斥的"
> 
> **Possible Origin**: 过去的负面经历？文化背景？
> 
> **Reframe**: "尊重地表达不同观点是专业性和建设性的体现"
> 
> **Practice**: 下次会议尝试用 "我还有一个角度..." 开头表达一个轻微不同的看法
> 
> 要我把这个认知突破记录下来吗？

---

**User**: "帮我看看这周有什么进步"

**Response**:
> 我来生成你的本周精进报告...
> 
> [Generate weekly report from memory files]

## Scripts

Use `scripts/generate_weekly_report.py` to automate weekly report generation:

```bash
python scripts/generate_weekly_report.py --week 2026-03-23
```
