# Bronze Tier on WSL - Important Information

**Issue Identified:** File System Watcher doesn't work in WSL
**Solution:** Use manual processing instead

---

## Why the Watcher Doesn't Work in WSL

You're running WSL (Windows Subsystem for Linux) with the vault on a Windows filesystem (`/mnt/c/...`).

**The Problem:**
- Obsidian runs as a Windows app
- When you create files in Obsidian, they're created on the Windows filesystem
- WSL doesn't receive filesystem events from Windows
- The Python `watchdog` library relies on Linux `inotify` events
- Result: The watcher never detects your files

**This is a known WSL limitation, not a bug in the AI Employee.**

---

## How to Use Bronze Tier in WSL

### Workflow

**1. Create tasks in Obsidian**
- Create .md files in `AI_Employee_Vault/Inbox/` folder
- Use templates or write your own content
- Save the files

**2. Process manually**
```bash
cd /mnt/c/Study/claude-code/hackathon-0
./process-inbox.sh
```

This will:
- Detect all files in Inbox
- Create action items in Needs_Action
- Show you what was processed

**3. Have Claude process the tasks**
- I (Claude) will read the action items
- Analyze them according to Company Handbook
- Create completion reports
- Move items to Done
- Update Dashboard

**4. Check results**
- Open Dashboard.md in Obsidian
- Review Done folder for completed work

---

## Quick Commands

### Process Inbox Files
```bash
./process-inbox.sh
```

### Check What's Pending
```bash
ls AI_Employee_Vault/Needs_Action/
```

### View Dashboard
```bash
cat AI_Employee_Vault/Dashboard.md
```

### Check Completed Work
```bash
ls AI_Employee_Vault/Done/
```

---

## Example Session

```bash
# 1. You create files in Obsidian Inbox folder
# (Create your tasks in Obsidian)

# 2. Process the inbox
./process-inbox.sh
# Output: ✅ Created action item for: Your_Task.md

# 3. Ask Claude to process
# Say: "Process the pending tasks"

# 4. Check results
cat AI_Employee_Vault/Dashboard.md
```

---

## Alternative: Native Linux Filesystem

If you want the real-time watcher to work, you have two options:

### Option 1: Move Vault to Native Linux Filesystem
```bash
# Move vault to Linux home directory
mv AI_Employee_Vault ~/AI_Employee_Vault

# Update .env file
cd ai-employee-watchers
echo "VAULT_PATH=~/AI_Employee_Vault" > .env

# Start watcher
./start-watcher.sh
```

**Downside:** Obsidian (Windows app) may have issues accessing Linux filesystem

### Option 2: Run Everything on Windows
- Install Python on Windows
- Run the watcher natively in Windows (not WSL)
- This will detect Obsidian file changes properly

**For Bronze Tier, manual processing is the simplest solution.**

---

## Current Status

✅ **Manual Processing Works Perfectly**
- Process inbox: `./process-inbox.sh`
- Claude analyzes tasks
- Dashboard updates
- Files move to Done

❌ **Real-time Watcher Doesn't Work in WSL**
- WSL filesystem limitation
- Not fixable without moving vault or using Windows Python

---

## What You've Accomplished

Despite the watcher limitation, your Bronze Tier is **fully functional**:

✅ Obsidian vault with Dashboard & Handbook
✅ Manual file processing (works great!)
✅ Claude Code integration (working)
✅ Folder structure (complete)
✅ Templates and examples (ready)
✅ All AI functionality documented

**Bronze Tier Status: COMPLETE** (with manual processing workflow)

---

## Next Steps

1. Use `./process-inbox.sh` whenever you add files to Inbox
2. Ask me to process the pending tasks
3. Check Dashboard for results
4. Continue using the system with this workflow

For Silver Tier, consider running on native Windows or Linux to enable real-time monitoring.

---

*WSL Limitation Documented | Manual Processing Workflow Established*
