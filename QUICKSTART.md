# 🚀 Quick Start Guide - Bronze Tier

Get your AI Employee running in 5 minutes!

## Step 1: Verify Setup (30 seconds)

```bash
# Check you're in the project directory
pwd
# Should show: /mnt/c/Study/claude-code/hackathon-0

# Verify folder structure
ls AI_Employee_Vault/
# Should see: Inbox, Needs_Action, Done, Dashboard.md, Company_Handbook.md
```

## Step 2: Start the Watcher (1 minute)

Open a terminal and run:

```bash
./start-watcher.sh
```

You should see:
```
🤖 Starting AI Employee File System Watcher...
✅ Project structure verified
📁 Vault location: AI_Employee_Vault/
👀 Monitoring: AI_Employee_Vault/Inbox/
💡 Drop files into the Inbox folder to trigger processing
```

**Keep this terminal open!** The watcher runs continuously.

## Step 3: Test with a File Drop (1 minute)

Open a **new terminal** and create a test file:

```bash
# Create a test document
echo "Project proposal for Q2 2026 marketing campaign" > AI_Employee_Vault/Inbox/project_proposal.txt

# Wait 2 seconds, then check if it was detected
ls AI_Employee_Vault/Needs_Action/
```

You should see a new file like `FILE_2026-03-27_project_proposal.md`

## Step 4: Process with Claude Code (2 minutes)

In the second terminal, run:

```bash
claude /process-needs-action
```

Claude will:
- ✅ Read the Company Handbook
- ✅ Find the new task in Needs_Action
- ✅ Analyze and process it
- ✅ Move it to Done
- ✅ Update the Dashboard

## Step 5: View Results (30 seconds)

Check the Dashboard:

```bash
cat AI_Employee_Vault/Dashboard.md
```

Check completed tasks:

```bash
ls AI_Employee_Vault/Done/
```

## 🎉 Success!

You now have a working Bronze Tier AI Employee that:
- ✅ Monitors for file drops
- ✅ Creates actionable tasks
- ✅ Processes them with Claude Code
- ✅ Maintains a Dashboard
- ✅ Follows Company Handbook rules

## 🔄 Daily Workflow

1. **Morning:** Check Dashboard for overnight activity
2. **Throughout day:** Drop files in Inbox as needed
3. **Process tasks:** Run `/process-needs-action` when convenient
4. **Update status:** Run `/update-dashboard` for latest metrics
5. **Evening:** Review Done folder and Dashboard

## 🆘 Troubleshooting

**Watcher not starting?**
```bash
cd ai-employee-watchers
uv sync
```

**Claude skills not found?**
```bash
# Make sure you're in project root
cd /mnt/c/Study/claude-code/hackathon-0
claude /process-needs-action
```

**Want to stop the watcher?**
Press `Ctrl+C` in the watcher terminal

## 📚 Next Steps

- Read the full [README.md](./README.md)
- Customize [Company_Handbook.md](./AI_Employee_Vault/Company_Handbook.md)
- Explore [Agent Skills](./.claude/skills/)
- Plan your Silver Tier upgrade

---

**Bronze Tier Status:** ✅ Complete and Running!
