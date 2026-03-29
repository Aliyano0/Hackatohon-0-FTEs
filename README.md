# AI Employee - Bronze Tier Implementation

A local-first Personal AI Employee built with Claude Code and Obsidian for autonomous task management.

## 🎯 Project Overview

This is a **Bronze Tier** implementation of the Personal AI Employee system that:
- Monitors file drops in an Inbox folder
- Creates actionable tasks in Obsidian vault
- Uses Claude Code Agent Skills to process tasks
- Maintains a real-time Dashboard
- Follows Company Handbook rules for decision-making

## 📋 Bronze Tier Features

✅ Obsidian vault with Dashboard and Company Handbook
✅ File System Watcher for monitoring drops
✅ Claude Code integration via Agent Skills
✅ Basic folder structure (Inbox, Needs_Action, Done)
✅ Automated task detection and logging

## 🏗️ Architecture

```
AI_Employee_Vault/          # Obsidian vault (GUI & Memory)
├── Dashboard.md            # Real-time status overview
├── Company_Handbook.md     # Operating rules & guidelines
├── Inbox/                  # Drop files here to trigger processing
├── Needs_Action/           # Tasks awaiting processing
├── Done/                   # Completed tasks
├── Plans/                  # Task plans and strategies
├── Logs/                   # System logs
├── Pending_Approval/       # Actions requiring human approval
├── Approved/               # Approved actions
└── Rejected/               # Rejected actions

ai-employee-watchers/       # Python watcher scripts
├── src/
│   └── ai_employee_watchers/
│       ├── base_watcher.py         # Base watcher class
│       └── filesystem_watcher.py   # File system monitor
└── .env                    # Configuration

.claude/skills/             # Claude Code Agent Skills
├── process-needs-action.md # Process pending tasks
└── update-dashboard.md     # Update dashboard metrics
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.10+
- UV package manager
- Claude Code CLI
- Obsidian (optional, for GUI)

### Installation

1. **Clone or navigate to the project:**
   ```bash
   cd /path/to/hackathon-0
   ```

2. **Install Python dependencies:**
   ```bash
   cd ai-employee-watchers
   uv sync
   ```

3. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env if needed (default settings work for Bronze Tier)
   ```

4. **Verify folder structure:**
   ```bash
   ls AI_Employee_Vault/
   # Should see: Inbox, Needs_Action, Done, Dashboard.md, Company_Handbook.md
   ```

## 📖 Usage

### Step 1: Start the File System Watcher

```bash
cd ai-employee-watchers
uv run python src/ai_employee_watchers/filesystem_watcher.py
```

The watcher will monitor `AI_Employee_Vault/Inbox/` for new files.

### Step 2: Drop a File to Test

In another terminal:
```bash
# Create a test file
echo "This is a test document" > AI_Employee_Vault/Inbox/test_document.txt
```

The watcher will detect it and create an action item in `Needs_Action/`.

### Step 3: Process Tasks with Claude Code

```bash
# Use the Agent Skill to process tasks
claude /process-needs-action
```

Claude will:
- Read the Company Handbook
- Check Needs_Action folder
- Process items according to rules
- Update the Dashboard
- Move completed items to Done

### Step 4: View Dashboard

```bash
cat AI_Employee_Vault/Dashboard.md
```

Or open `AI_Employee_Vault` in Obsidian for a visual interface.

## 🎮 Available Agent Skills

### `/process-needs-action`
Processes all pending items in the Needs_Action folder according to Company Handbook rules.

### `/update-dashboard`
Updates the Dashboard with current metrics and recent activity.

## 📊 Workflow Example

1. **File Drop:** User drops `invoice.pdf` into `Inbox/`
2. **Detection:** Watcher creates `FILE_2026-03-27_invoice.md` in `Needs_Action/`
3. **Processing:** User runs `/process-needs-action`
4. **Analysis:** Claude reads the file, determines action needed
5. **Decision:** Based on Company Handbook, creates approval request or processes automatically
6. **Completion:** Moves to `Done/`, updates Dashboard
7. **Review:** User checks Dashboard for summary

## 🔧 Configuration

Edit `.env` in `ai-employee-watchers/`:

```bash
# Vault location
VAULT_PATH=../AI_Employee_Vault

# Watcher interval (seconds)
FILESYSTEM_CHECK_INTERVAL=5

# Development mode (prevents real actions)
DRY_RUN=true
```

## 🛡️ Security

- All data stays local (no cloud sync in Bronze Tier)
- Sensitive actions require approval (see Company_Handbook.md)
- Audit logs maintained in Logs/ folder
- DRY_RUN mode enabled by default

## 📝 Company Handbook Rules

The AI Employee follows rules defined in `Company_Handbook.md`:

**Auto-Approve:**
- Read/analyze files
- Create reports
- Organize content

**Require Approval:**
- Send emails
- Financial transactions
- Delete files

## 🐛 Troubleshooting

**Watcher not detecting files:**
- Ensure you're dropping files in `AI_Employee_Vault/Inbox/`
- Check watcher is running (should show "Monitoring folder" message)
- Verify folder permissions

**Claude Code can't find skills:**
- Ensure you're in the project root directory
- Skills should be in `.claude/skills/`
- Try running `claude --help` to verify installation

**Dashboard not updating:**
- Run `/update-dashboard` manually
- Check for errors in terminal output
- Verify Dashboard.md exists and is writable

## 🎯 Next Steps (Silver Tier)

To upgrade to Silver Tier, add:
- Gmail watcher for email monitoring
- WhatsApp integration
- MCP server for external actions
- Human-in-the-loop approval workflow
- Scheduled automation via cron

## 📚 Resources

- [Hackathon Guide](./Personal%20AI%20Employee%20Hackathon%200%20Building%20Autonomous%20FTEs%20in%202026.md)
- [Claude Code Documentation](https://docs.anthropic.com/claude/docs/claude-code)
- [Agent Skills Guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

## 📄 License

This is a hackathon project for educational purposes.

---

**Status:** ✅ Bronze Tier Complete
**Last Updated:** 2026-03-27
