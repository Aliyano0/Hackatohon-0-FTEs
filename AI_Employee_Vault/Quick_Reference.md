# 🎯 Quick Reference - AI Employee

## 📁 Folder Guide

| Folder | Purpose | What to Do |
|--------|---------|------------|
| **Inbox/** | Drop new tasks here | Create .md files with your tasks |
| **Needs_Action/** | Auto-generated tasks | Review what needs processing |
| **Done/** | Completed work | Check results and analysis |
| **Plans/** | Project plans | Future use (Silver Tier) |
| **Logs/** | System logs | JSON files (not visible in Obsidian) |
| **Pending_Approval/** | Awaiting approval | Future use (Silver Tier) |

---

## ⚡ Quick Commands

### Start the Watcher
```bash
cd /mnt/c/Study/claude-code/hackathon-0
./start-watcher.sh
```

### Process Tasks
```bash
claude /process-needs-action
```

### Update Dashboard
```bash
claude /update-dashboard
```

### View Dashboard
Just open [[Dashboard]] in Obsidian!

---

## 📝 File Naming Tips

### ✅ Good Names (Obsidian-friendly)
- `Client_Meeting_2026-03-27.md`
- `Project_Proposal_Acme.md`
- `Weekly_Review_March.md`
- `Task_List_2026-03-27.md`

### ❌ Avoid
- `document.txt` (not .md)
- `file` (no extension)
- `my file.md` (spaces work but underscores are cleaner)

---

## 🏷️ Useful Tags

Add these to your files for better organization:

- `#urgent` - High priority items
- `#client` - Client-related work
- `#project` - Project files
- `#meeting` - Meeting notes
- `#review` - Weekly/monthly reviews
- `#task` - Task lists
- `#proposal` - Proposals and quotes

---

## 🔄 Typical Workflow

```
1. Create task.md in Inbox/
   ↓
2. Watcher detects it
   ↓
3. Action item created in Needs_Action/
   ↓
4. Run: claude /process-needs-action
   ↓
5. Check Done/ for results
   ↓
6. Review Dashboard for updates
```

---

## 🎨 Obsidian Tips

### Quick Open
`Ctrl/Cmd + O` - Open any file quickly

### Create Link
`[[File Name]]` - Link to another note

### Search
`Ctrl/Cmd + Shift + F` - Search all files

### Graph View
`Ctrl/Cmd + G` - See connections between notes

### Command Palette
`Ctrl/Cmd + P` - Access all commands

---

## 🚨 Troubleshooting

| Problem | Solution |
|---------|----------|
| Can't see my files | Make sure they're .md files, not .txt |
| Watcher not working | Run `./start-watcher.sh` from project root |
| No action items created | Check that file is in Inbox/ folder |
| Dashboard not updating | Run `claude /update-dashboard` |
| Skills not found | Make sure you're in project root directory |

---

## 📊 What AI Employee Can Do (Bronze Tier)

### ✅ Auto-Approve (No permission needed)
- Read and analyze files
- Create reports and summaries
- Organize and categorize content
- Generate insights and recommendations
- Update Dashboard

### ⏳ Requires Approval (Silver Tier)
- Send emails
- Make payments
- Delete files
- External communications

---

## 🎯 Daily Checklist

- [ ] Check [[Dashboard]] for status
- [ ] Review Needs_Action/ folder
- [ ] Process any pending tasks
- [ ] Check Done/ for completed work
- [ ] Drop new tasks in Inbox/ as needed

---

## 📚 Templates Available

- [[Template_Project_Brief]] - New projects
- [[Template_Task_List]] - Daily tasks
- [[Template_Meeting_Agenda]] - Meeting planning

---

## 🔗 Important Links

- [[Home]] - Main navigation
- [[Dashboard]] - Current status
- [[Company_Handbook]] - Operating rules
- [[README]] - Full Obsidian guide

---

*Keep this page handy for quick reference!*
