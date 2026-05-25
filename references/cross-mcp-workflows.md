# Slack Cross-MCP Workflows

## Slack + GitHub: Development Notifications

### PR opened → Notify reviewers
```
GITHUB: create_pull_request(title: "feat: payment retry") → {number: 42}
SLACK: send_message(channel: "#code-review", text: "🔀 *PR #42 needs review*\n*feat: payment retry* by @engineer\n+150/-30 | Base: main\nhttps://github.com/org/repo/pull/42")
```

### PR merged → Deploy notification
```
GITHUB: merge_pull_request(number: 42)
SLACK: send_message(channel: "#deploys", text: "✅ *Merged to main*: feat: payment retry (#42)\nDeploy to staging triggered automatically.")
```

## Slack + ITSM: Incident Management

### P1 incident → Create war room
```
ITSM: create_ticket(priority: "critical", subject: "DB outage") → {id: "INC-1001"}
SLACK: create_channel(name: "incident-1001")
SLACK: set_channel_topic(topic: "P1: DB outage | IC: @dba-lead | Status: Investigating")
SLACK: send_message(channel: "incident-1001", text: "🚨 *P1 Incident*\n...")
SLACK: add_bookmark(title: "Ticket", url: "https://itsm/INC-1001")
SLACK: add_bookmark(title: "Runbook", url: "https://wiki/db-recovery")
```

### Incident resolved → Close channel
```
ITSM: close_ticket(id: "INC-1001", resolution: "Failover to replica")
SLACK: send_message(channel: "incident-1001", text: "✅ *Incident Resolved*\n*Resolution:* Failover to replica\n*Duration:* 45 min\n*RCA:* Scheduled for tomorrow\n\nThis channel will be archived in 48h.")
SLACK: set_channel_topic(topic: "RESOLVED: DB outage | RCA pending")
```

## Slack + CRM: Sales Notifications

### Deal closed → Celebrate
```
CRM: move_deal_stage(stage: "Closed Won") → deal
CRM: get_deal(id) → {name: "Acme Enterprise", value: 75000, owner: "Sarah"}
SLACK: send_message(channel: "#sales-wins", text: "🎉 *Deal Closed!*\n*Acme Enterprise* — $75,000\nOwner: @sarah\n🥂 Congrats!")
```

### Deal at risk → Alert owner
```
CRM: search_deals(filter: "no_activity > 21 days") → stalled deals
SLACK: send_message(channel: "#sales-alerts", text: "⚠️ *Stalled Deals*\n• Acme Renewal ($50k) — 21 days no activity\n• TechCo Expansion ($30k) — 28 days\n\nOwners: please update or close.")
```

## Slack + CI/CD: Pipeline Alerts

### Build failed → Alert team
```
CICD: cicd_pipeline_status(branch: "main") → {status: "failed", step: "test"}
SLACK: send_message(channel: "#engineering", text: "❌ *Build Failed on main*\nStep: test\nCommit: abc123 by @dev\nLogs: https://ci.company.com/run/456\n\n@dev please investigate.")
```

### Deploy to production → Announce
```
CICD: cicd_deploy(env: "production") → {status: "success", version: "2.3.1"}
SLACK: send_message(channel: "#deploys", text: "🚀 *Production Deploy*\nbilling-service v2.3.1\nChanges: feat: payment retry (#42)\nDashboard: https://grafana/billing")
```

## Slack + Customer Service: Escalation

### VIP customer escalation
```
CS: escalate(id: "conv-123", reason: "Enterprise customer, production issue")
CS: get_customer_profile(id) → {name: "Acme Corp", plan: "Enterprise", health: 40}
SLACK: send_message(channel: "#cs-escalations", text: "🚨 *VIP Escalation*\n*Customer:* Acme Corp (Enterprise, health: 40)\n*Issue:* Production outage\n*Conv:* conv-123\n*Active deal:* $120k renewal\n\n@cs-lead immediate attention needed")
```

## Slack + Payments: Financial Alerts

### Large payment approved
```
PAYMENTS: execute_approved_intent(id: "pi_big") → {amount: 500000, status: "Executed"}
SLACK: send_message(channel: "#finance-ops", text: "💰 *Payment Executed*\n$5,000.00 collected from Acme Corp\nApproved by: @cfo\nReference: order_789")
```
