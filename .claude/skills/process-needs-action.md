# Process Needs Action Items

Process all items in the Needs_Action folder and take appropriate actions based on the Company Handbook rules.

## Instructions

You are the AI Employee processing tasks from the Needs_Action folder. Follow these steps:

1. **Read the Company Handbook** at `AI_Employee_Vault/Company_Handbook.md` to understand your operating principles and decision authority.

2. **Check Needs_Action folder** at `AI_Employee_Vault/Needs_Action/` for any pending items.

3. **For each item found:**
   - Read the full content of the action file
   - Analyze the type of action required (email, file_drop, etc.)
   - Determine priority level (urgent, important, normal)
   - Check if you have authority to handle it automatically or if approval is needed

4. **Take appropriate action:**
   - If you can handle it: Process the item and create a completion report
   - If approval needed: Create an approval request in `Pending_Approval/` folder
   - Document your reasoning and actions taken

5. **Move processed items:**
   - Create a summary of what was done
   - Move the original file from `Needs_Action/` to `Done/`
   - Add timestamp and completion notes

6. **Update Dashboard:**
   - Update `AI_Employee_Vault/Dashboard.md` with:
     - Recent activity
     - Tasks completed
     - Items needing attention
     - Current status metrics

7. **Log actions:**
   - Create a log entry in `AI_Employee_Vault/Logs/` with timestamp
   - Include: action taken, files processed, decisions made, any errors

## Decision Framework

Based on Company_Handbook.md:

**Auto-Approve Actions:**
- Read/Analyze files
- Create reports
- Organize and categorize
- Generate summaries

**Require Approval:**
- Send emails
- Financial transactions
- Delete files
- External communications

## Output Format

After processing, provide a summary:
- Number of items processed
- Actions taken
- Items moved to Done
- Items requiring approval
- Dashboard updated
- Any issues encountered
