# Slack Collaboration Skill

> Full Slack workspace orchestration for AI agents — messages, threads, channels, canvases, search, and scheduled posts with cross-MCP integration for incidents, deploys, and sales wins.

[![Skill Standard](https://img.shields.io/badge/standard-agentskills.io-blue)](https://agentskills.io)
[![MCP Server](https://img.shields.io/badge/mcp--server-mcp--slack-green)](https://github.com/zavora-ai/mcp-slack)
[![ADK-Rust Enterprise](https://img.shields.io/badge/ADK--Rust-Enterprise-purple.svg)](https://enterprise.adk-rust.com)
[![License](https://img.shields.io/badge/license-Apache--2.0-orange)](LICENSE)

## What This Skill Does

This skill orchestrates 27 Slack tools into **structured communication workflows** — ensuring messages go to the right channel, threads stay organized, and cross-system events (deploys, incidents, deals) get proper Slack notifications.

| Workflow | Tool Calls | What It Achieves |
|----------|-----------|------------------|
| Send Message | 1-2 | Right channel, proper formatting, urgency signals |
| Search & Find | 2-3 | Find messages with full thread context |
| Channel Management | 4-5 | Create + configure + bookmark + welcome message |
| Scheduled Messages | 1-2 | Future delivery with timezone awareness |
| Canvas Management | 1-2 | Rich documents for wikis and status pages |

## Installation

```bash
# Claude Code
git clone https://github.com/zavora-ai/skill-slack-collaboration.git \
  ~/.skills/skills/slack-collaboration

# ADK-Rust
cp -r slack-collaboration /path/to/project/.skills/skills/
```

## Requirements

**Required:**
- `mcp-slack` server connected with bot token (`xoxb-...`)

**Optional:**
- `mcp-github` — PR and merge notifications
- `mcp-cicd` — deploy alerts
- `mcp-itsm` — incident channel automation
- `mcp-crm` — deal win celebrations

## Folder Structure

```
slack-collaboration/
├── SKILL.md                      # Main skill (loaded on trigger)
├── assets/
│   └── message-templates.md      # Reusable message formats
├── references/
│   ├── tool-sequences.md         # 27 tools + formatting reference
│   ├── cross-mcp-workflows.md    # Slack + GitHub/ITSM/CRM/CI/CD
│   └── examples.md               # 4 real-world scenarios
├── README.md
└── LICENSE
```

## Example

**User:** "Set up an incident channel for the payment outage"

**Agent behavior:**
1. Verifies channel doesn't exist
2. Creates `#incident-payment-outage`
3. Sets topic with P1 status and IC
4. Adds dashboard bookmark
5. Posts structured incident briefing

**Result:** Fully configured incident channel ready for response team.

## Success Criteria

| Metric | Target |
|--------|--------|
| Trigger rate | 90% on Slack-related queries |
| Message quality | Proper formatting, threading, channel targeting |
| Zero misdirected messages | Always verify channel before posting |
| Cross-MCP integration | Seamless notifications from other systems |

## Contributors

| [<img src="https://github.com/jkmaina.png" width="80px;" alt=""/><br /><sub><b>James Karanja Maina</b></sub>](https://github.com/jkmaina) |
|:---:|

## License

Apache-2.0

---

Part of the [ADK-Rust Enterprise](https://enterprise.adk-rust.com) skills ecosystem.

Built with ❤️ by [Zavora AI](https://zavora.ai)
