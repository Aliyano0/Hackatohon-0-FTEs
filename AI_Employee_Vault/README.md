# 📖 AI Employee - Obsidian User Guide

Welcome to your AI Employee vault! This guide will help you use the system effectively within Obsidian.

## 🗂️ Folder Structure

### [[Dashboard]]
Your main control center - check this daily for status updates and recent activity.

### [[Company_Handbook]]
Rules and guidelines that govern how your AI Employee operates.

### 📥 Inbox/
Drop new .md files here to trigger processing. The File System Watcher will detect them and create action items.

### 📋 Needs_Action/
Tasks waiting to be processed. These are auto-generated when files are dropped in Inbox.

### ✅ Done/
Completed tasks and their analysis reports. Review these to see what your AI Employee accomplished.

### 📝 Plans/
Task plans and strategies (Silver Tier feature).

### 📊 Logs/
System logs in JSON format (not visible in Obsidian, but accessible via file browser).

### ⏳ Pending_Approval/
Actions requiring your approval before execution (Silver Tier feature).

### ✓ Approved/
Actions you've approved (Silver Tier feature).

### ✗ Rejected/
Actions you've rejected (Silver Tier feature).

---

## 🚀 How to Use

### Step 1: Create a Task
Create a new .md file in the **Inbox/** folder with your task or document.

Example:
```markdown
# Client Meeting Notes

Client: Acme Corp
Date: 2026-03-27
Topic: Q2 Strategy

Action items:
- Send proposal by Friday
- Schedule follow-up call
- Prepare budget estimate
```

### Step 2: Watcher Detects It
The File System Watcher (running in background) will detect the new file and create an action item in **Needs_Action/**.

### Step 3: Process with Claude Code
Open terminal and run:
```bash
claude /process-needs-action
```

Or manually review the action items in **Needs_Action/** folder.

### Step 4: Review Results
Check the **Done/** folder for completed analysis reports and the **Dashboard** for updated metrics.

---

## 📝 Tips for Obsidian Users

### Use Markdown Format
Always create .md files, not .txt files. Obsidian won't show .txt files.

### Link Between Notes
Use `[[Note Name]]` to create links between notes in your vault.

### Use Tags
Add tags like `#urgent`, `#project`, `#client` to organize your tasks.

### Templates
Create templates in Obsidian for common task types:
- Client meeting notes
- Project proposals
- Weekly reviews
- Task lists

### Graph View
Use Obsidian's Graph View to visualize connections between your tasks and projects.

---

## 🎯 Example Workflows

### Workflow 1: Client Email Processing
1. Copy email content into new .md file in Inbox/
2. Watcher detects and creates action item
3. AI Employee analyzes and suggests response
4. Review in Done/ folder

### Workflow 2: Project Planning
1. Create project brief in Inbox/
2. AI Employee analyzes requirements
3. Creates project plan in Plans/
4. Updates Dashboard with new project

### Workflow 3: Daily Review
1. Open Dashboard each morning
2. Check "Needs Attention" section
3. Review completed tasks in Done/
4. Plan your day based on AI insights

---

## 🔍 Current Status

Check your [[Dashboard]] for real-time status:
- Pending tasks
- Completed today
- Active projects
- Items needing attention

---

## 📚 Quick Links

- [[Dashboard]] - Your main control center
- [[Company_Handbook]] - Operating rules
- [Done/](Done/) - Completed tasks
- [Needs_Action/](Needs_Action/) - Pending tasks

---

## 🆘 Troubleshooting

**Q: I don't see my files in Obsidian**
A: Make sure they're .md files, not .txt. Obsidian only shows markdown files.

**Q: How do I trigger processing?**
A: Drop .md files in Inbox/, then run `claude /process-needs-action` in terminal.

**Q: Where are the logs?**
A: Logs are in JSON format in the Logs/ folder. View them in a text editor or file browser.

---

*Your AI Employee is ready to work! Start by checking the [[Dashboard]].*
