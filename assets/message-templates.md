# Slack Message Templates

## Deploy Notification
```
🚀 *Production Deploy Complete*

*Service:* {service_name}
*Version:* {version}
*Environment:* {environment}
*Commit:* {commit_message} (#{pr_number})
*Dashboard:* {monitoring_url}

All health checks passing ✅
```

## Incident Declaration
```
🚨 *P1 Incident Declared: {title}*

*Impact:* {impact_description}
*Started:* {start_time}
*IC:* @{incident_commander}
*Status:* Investigating

---
📋 *Channel Rules:*
• Status updates as top-level messages
• Discussion in threads
• Tag @here for critical updates only
```

## Incident Resolved
```
✅ *Incident Resolved: {title}*

*Resolution:* {resolution_summary}
*Duration:* {duration}
*Impact:* {impact_summary}
*RCA:* {rca_status}

This channel will be archived in 48h.
```

## PR Review Request
```
🔀 *PR #{number} needs review*

*{title}* by @{author}
+{additions}/-{deletions} | Base: {base_branch}
{pr_url}
```

## Deal Won
```
🎉 *Deal Closed!*

*{deal_name}* — ${value}
Owner: @{owner}
🥂 Congrats to the team!
```

## SLA Warning
```
⚠️ *SLA Breach Imminent*

*Ticket:* {ticket_id}
*Customer:* {customer_name} ({plan})
*Time remaining:* {remaining}
*Assigned:* @{assignee}

Please respond immediately.
```
