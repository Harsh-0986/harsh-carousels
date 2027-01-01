# Research

Pi has no web search of its own. Use these two commands.

Search:

```bash
curl -s https://api.tavily.com/search \
  -H "Authorization: Bearer $TAVILY_API_KEY" -H "Content-Type: application/json" \
  -d '{"query":"YOUR SEARCH","topic":"general","time_range":"month","max_results":6}'
```

Use `"topic":"news"` and `"time_range":"week"` for fresh news.

Read a page:

```bash
curl -s https://api.tavily.com/extract \
  -H "Authorization: Bearer $TAVILY_API_KEY" -H "Content-Type: application/json" \
  -d '{"urls":["https://EXAMPLE.com/page"]}' | head -c 15000
```

Use at most 15 searches and 10 page reads per run.

## 1. Find 5 topics

Read `posted.md` first. Then search across at least 3 of these areas:

- AI agents and automations that replace manual work
- New models or developer tools, and what they change in practice
- Slow software, databases and cloud costs
- Integrations, APIs and things that break in production
- What it costs to build software, and how to avoid waste

Write 5 specific topics. "AI agents" is too broad. "Why most AI agents fail after the demo" is a topic.

## 2. Pick one

Score each topic 1 to 5 on every line and add them up:

| Question                                                | Points |
| ------------------------------------------------------- | ------ |
| Would an agency owner or founder stop scrolling for it? | 1 to 5 |
| Can the reader do something about it this week?         | 1 to 5 |
| Are there at least 2 strong, recent sources?            | 1 to 5 |
| Is it different from everything in `posted.md`?         | 1 to 5 |
| Can it be said as one clear problem or result?          | 1 to 5 |

Take the highest score. Throw out any topic with fewer than 2 real sources or one that repeats the last 30 posts.

## 3. Research it

- Open at least 3 pages. Search snippets are not enough.
- Prefer the original source: official docs, the study itself, the company's own post. Avoid pages that only repeat others.
- Check every number on the page it came from. Two sources disagree? Use the original, or leave it out.
- Keep the 3 or 4 strongest points. Drop the rest.

## 4. Save `notes.md` in today's folder

```markdown
# Topic

One sentence: what the reader will learn.

## Scores

All 5 topics with their totals.

## Facts

- Fact in your own words | Source name, year | URL

## Slide plan

1. Cover: ...
2. ...
```
