# Slack Tool Sequences Reference

## Tool Inventory (mcp-slack, 27 tools)

### Read (16)
| Tool | Purpose |
|------|---------|
| `list_channels` | List public/private channels |
| `list_channels_paginated` | Paginated channel list |
| `get_channel_history` | Recent messages in a channel |
| `get_history_paginated` | Paginated history |
| `get_thread` | Thread replies for a message |
| `search_messages` | Search across all channels |
| `list_users` | Workspace users |
| `get_user` | User profile by ID |
| `list_members` | Channel members |
| `list_dms` | DM conversations |
| `list_emoji` | Custom emoji |
| `list_files` | Files in a channel |
| `get_file` | File metadata + download URL |
| `read_canvas` | Canvas content as markdown |
| `list_bookmarks` | Channel bookmarks |
| `list_scheduled_messages` | Pending scheduled messages |

### Write (11)
| Tool | Risk | Purpose |
|------|------|---------|
| `send_message` | external | Post to channel or thread |
| `open_dm` | external | Open DM with user(s) |
| `add_reaction` | external | React with emoji |
| `set_channel_topic` | external | Set channel topic |
| `upload_file` | external | Upload text file |
| `create_channel` | external | Create channel |
| `create_canvas` | external | Create rich document |
| `update_canvas` | external | Update canvas content |
| `add_bookmark` | external | Add bookmark link |
| `schedule_message` | external | Schedule future message |
| `delete_scheduled_message` | external | Cancel scheduled |

## Sequence: Post to Channel (1-2 calls)

```
1. [Optional] list_channels(limit: 100)
   → Find channel ID by name (if not already known)

2. send_message(
     channel: "C0123ABCDEF",
     text: "✅ *Deploy Complete*\nService: billing v2.3.1\nEnvironment: production",
     thread_ts: null  # top-level message
   )
```

## Sequence: Thread Reply (2 calls)

```
1. get_channel_history(channel: "C0123ABCDEF", limit: 10)
   → Find parent message ts: "1705600000.000100"

2. send_message(
     channel: "C0123ABCDEF",
     text: "Update: deployment verified, all health checks passing.",
     thread_ts: "1705600000.000100"
   )
```

## Sequence: Create Incident Channel (4 calls)

```
1. create_channel(name: "incident-1001", is_private: false)
   → {id: "C_NEW_123"}

2. set_channel_topic(
     channel: "C_NEW_123",
     topic: "P1: VPN outage | IC: @oncall | Status: Investigating"
   )

3. add_bookmark(
     channel: "C_NEW_123",
     title: "ITSM Ticket",
     url: "https://itsm.company.com/INC-1001"
   )

4. send_message(
     channel: "C_NEW_123",
     text: "🚨 *P1 Incident Declared*\n\n*Issue:* VPN outage affecting Nairobi office\n*Impact:* All users (200+)\n*IC:* @oncall\n*Status:* Investigating\n\n---\n📋 Use threads for discussion\n🔄 Status updates as top-level messages\n✅ Resolution will be posted here"
   )
```

## Sequence: Search and Summarize (2-3 calls)

```
1. search_messages(query: "deploy production in:#engineering after:2025-01-15")
   → [{ts: "...", text: "Deployed billing v2.3.0...", channel: "C_ENG", user: "U_DEV1"}]

2. [Optional] get_thread(channel: "C_ENG", ts: "message_ts")
   → Get full thread context

3. [Optional] get_user(user_id: "U_DEV1")
   → Get user name for attribution
```

## Sequence: Create Project Canvas (2 calls)

```
1. create_canvas(
     channel: "C_PROJ_123",
     title: "Project Alpha — Status",
     content: "# Project Alpha\n\n## Status: 🟢 On Track\n\n## Key Dates\n- Sprint end: Jan 24\n- Release: Feb 1\n\n## Open Items\n- [ ] API review\n- [ ] Load testing\n- [x] Schema migration"
   )

2. add_bookmark(
     channel: "C_PROJ_123",
     title: "📋 Project Status",
     url: "slack://canvas/CANVAS_ID"
   )
```

## Message Formatting Reference

```
*bold text*
_italic text_
~strikethrough~
`inline code`
```code block```
> blockquote
• bullet (use actual bullet char or - )
<@U123> — mention user
<!here> — notify active members
<!channel> — notify all members
<#C123> — link to channel
<https://url.com|Link Text> — hyperlink
:emoji_name: — emoji
```

## Urgency Emoji Convention

| Level | Emoji | When |
|-------|-------|------|
| Critical | 🚨 | Production down, data loss, security breach |
| Warning | ⚠️ | SLA at risk, degraded service, needs attention |
| Info | ℹ️ | FYI, status update, non-urgent |
| Success | ✅ | Deploy complete, issue resolved, task done |
| Celebration | 🎉 | Deal won, milestone reached, launch |
