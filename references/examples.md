# Slack Skill Examples

## Example 1: "Post a deploy notification to #engineering"

**User says:** "Let the team know we just deployed billing v2.3.1 to production"

**Skill routes to:** WORKFLOW 1 (Send Message)

**Tool calls:**
```
1. list_channels(limit: 100)
   → [{id: "C_ENG", name: "engineering"}, ...]

2. send_message(
     channel: "C_ENG",
     text: "🚀 *Production Deploy Complete*\n\n*Service:* billing-service\n*Version:* v2.3.1\n*Environment:* production\n*Time:* Just now\n\nAll health checks passing ✅"
   )
```

**Response:**
```
✅ Posted to #engineering:

🚀 Production Deploy Complete
Service: billing-service v2.3.1
Environment: production
All health checks passing ✅
```

## Example 2: "Find what was discussed about the API migration"

**User says:** "Search for messages about the API migration plan"

**Skill routes to:** WORKFLOW 2 (Search & Find)

**Tool calls:**
```
1. search_messages(query: "API migration plan")
   → [
       {ts: "1705600000.001", channel: "C_ENG", user: "U_LEAD", text: "Here's the API migration plan for Q1..."},
       {ts: "1705500000.002", channel: "C_ARCH", user: "U_ARCH", text: "Migration timeline: Phase 1 by Feb..."}
     ]

2. get_thread(channel: "C_ENG", ts: "1705600000.001")
   → [{text: "Phase 1: deprecate v1 endpoints"}, {text: "Phase 2: migrate clients"}, ...]
```

**Response:**
```
## Found: API Migration Discussion

**Main thread** in #engineering (3 days ago, @tech-lead):
> "Here's the API migration plan for Q1..."

Thread has 8 replies covering:
- Phase 1: Deprecate v1 endpoints (Feb)
- Phase 2: Migrate clients (March)
- Phase 3: Remove v1 (April)

Also mentioned in #architecture by @architect:
> "Migration timeline: Phase 1 by Feb..."

Want me to get the full thread details?
```

## Example 3: "Create an incident channel for the payment outage"

**User says:** "We have a P1 payment outage. Set up an incident channel."

**Skill routes to:** WORKFLOW 3 (Channel Management)

**Tool calls:**
```
1. list_channels(limit: 200)
   → Verify "incident-payment-outage" doesn't exist

2. create_channel(name: "incident-payment-outage", is_private: false)
   → {id: "C_INC_NEW"}

3. set_channel_topic(
     channel: "C_INC_NEW",
     topic: "P1: Payment gateway outage | IC: TBD | Status: Investigating | Started: 2025-01-18 10:30 UTC"
   )

4. add_bookmark(channel: "C_INC_NEW", title: "📊 Payment Dashboard", url: "https://grafana.company.com/payments")

5. send_message(
     channel: "C_INC_NEW",
     text: "🚨 *P1 Incident Declared: Payment Gateway Outage*\n\n*Impact:* All payment processing is failing\n*Started:* 10:30 UTC\n*IC:* Awaiting assignment\n\n---\n📋 *Channel Rules:*\n• Status updates as top-level messages\n• Discussion in threads\n• Tag @here for critical updates only\n\n*Next steps:* Assign IC, begin investigation"
   )
```

**Response:**
```
✅ Incident channel created: #incident-payment-outage

- Topic set with P1 status
- Payment dashboard bookmarked
- Initial briefing posted

Channel is ready. Who should be the Incident Commander?
```

## Example 4: "Schedule the Monday standup reminder"

**User says:** "Schedule a standup reminder for Monday at 9am in #team-backend"

**Skill routes to:** WORKFLOW 4 (Scheduled Messages)

**Tool calls:**
```
1. list_channels(limit: 100)
   → [{id: "C_TEAM", name: "team-backend"}]

2. schedule_message(
     channel: "C_TEAM",
     text: "🧍 *Daily Standup Reminder*\n\nTime to share your update:\n• What did you do yesterday?\n• What are you working on today?\n• Any blockers?\n\nPost in thread 👇",
     post_at: 1705910400  # Monday 9:00 AM UTC
   )
   → {id: "scheduled_msg_123", post_at: 1705910400}
```

**Response:**
```
✅ Standup reminder scheduled

Channel: #team-backend
Time: Monday, Jan 22 at 9:00 AM
Message ID: scheduled_msg_123

Want me to make this recurring (I'd need to schedule each one individually)?
```
