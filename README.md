# GitHub User Activity CLI

A command-line tool that fetches a GitHub user's recent public activity and
displays it in the terminal.

Built as part of the
[roadmap.sh backend project list](https://roadmap.sh/backend/projects) —
project spec: https://roadmap.sh/projects/github-user-activity

## Usage

```bash
python3 github_activity.py <username>
```

Example:

```bash
python3 github_activity.py Karafakioglu
```

## Example output

```
User Karafakioglu deleted Karafakioglu/github-user-activity
User Karafakioglu pushed 7 commit/s to Karafakioglu/Task-Tracker
User Karafakioglu started watching omkarcloud/botasaurus
user Karafakioglu created branch main in Karafakioglu/github-user-activity
user Karafakioglu created branch master in Karafakioglu/github-user-activity
user Karafakioglu created branch main in Karafakioglu/Task-Tracker
```

## What it does

Fetches the last 90 days of a user's public GitHub activity from the
[GitHub Events API](https://api.github.com/users/{username}/events) and
prints a human-readable summary, grouped by event type:

- **Deleted** branches/tags
- **Pushed** — count of push events per repo
- **Watched** (starred) repos
- **Created** branches, tags, or repositories — with the specific ref type
  and name shown
- Any other event type falls back to a generic line showing the raw event
  type and repo, so nothing is silently dropped

## Built with

Python standard library only, per the project spec:

- `sys` — reading the username from command-line arguments
- `urllib.request` / `urllib.error` — making the API request and handling
  HTTP/network failures
- `json` — parsing the API response

No external packages required.

## Notes & limitations

- **"Pushed X commit/s" reflects the number of push *events*, not the number
  of individual commits.** GitHub's public Events API does not include a
  commit count or commit list on `PushEvent` payloads (older docs/tutorials
  sometimes suggest otherwise) — only push metadata like `ref`, `head`, and
  `before`. So this counts how many times `git push` was run against a repo,
  not how many commits were included in each push.
- Event types outside the ones explicitly handled above (e.g. `IssuesEvent`,
  `ForkEvent`, `PullRequestEvent`) are shown via a generic fallback message
  rather than a fully custom one.
- A user with no recent public activity will return an empty response from
  the API (this is expected behavior, not an error).