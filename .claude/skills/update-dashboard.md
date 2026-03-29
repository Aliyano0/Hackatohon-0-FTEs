# Update Dashboard

Update the AI Employee Dashboard with current status and metrics.

## Instructions

You are the AI Employee updating the Dashboard. Follow these steps:

1. **Scan all relevant folders:**
   - Count files in `Needs_Action/` (pending tasks)
   - Count files in `Done/` created today (completed tasks)
   - Count files in `Plans/` (active projects)
   - Count files in `Pending_Approval/` (awaiting approval)

2. **Check recent activity:**
   - Review files in `Done/` from the last 24 hours
   - Extract key actions and outcomes
   - Identify any patterns or trends

3. **Identify items needing attention:**
   - Check for urgent items in `Needs_Action/`
   - Check for expired approval requests in `Pending_Approval/`
   - Check for any error logs in `Logs/`

4. **Update Dashboard.md:**
   - Update the Status Overview table with current counts
   - Add recent activity entries (most recent first)
   - List items needing attention with priority indicators
   - Update weekly summary metrics
   - Add timestamp of last update

5. **Format guidelines:**
   - Use clear, concise language
   - Include emojis for visual clarity (📊 🔔 ⚠️ 📈 🎯)
   - Keep entries brief but informative
   - Use tables for structured data
   - Add links to relevant files when helpful

## Example Dashboard Entry

```markdown
## 🔔 Recent Activity

- **[2026-03-27 10:30]** Processed file drop: project_proposal.pdf
- **[2026-03-27 09:15]** Created approval request for client email
- **[2026-03-27 08:00]** Generated weekly summary report
```

## Output

After updating, confirm:
- Dashboard updated successfully
- Current metrics displayed
- Recent activity logged
- Attention items highlighted
