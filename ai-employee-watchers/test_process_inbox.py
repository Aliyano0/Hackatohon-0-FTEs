"""Test script to manually process Inbox folder once."""
import sys
from pathlib import Path
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from ai_employee_watchers.filesystem_watcher import DropFolderHandler
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('TestProcessor')

def process_inbox_once(vault_path: str):
    """Process all files in Inbox folder once."""
    vault = Path(vault_path)
    inbox = vault / 'Inbox'

    if not inbox.exists():
        logger.error(f"Inbox folder not found: {inbox}")
        return

    # Create handler
    handler = DropFolderHandler(vault_path, logger)

    # Get all files in Inbox
    files = [f for f in inbox.iterdir() if f.is_file() and not f.name.startswith('.')]

    if not files:
        logger.info("No files found in Inbox")
        return

    logger.info(f"Found {len(files)} file(s) in Inbox")

    # Process each file
    for file_path in files:
        logger.info(f"Processing: {file_path.name}")
        try:
            handler.create_metadata(file_path)
            logger.info(f"✅ Created action item for: {file_path.name}")
        except Exception as e:
            logger.error(f"❌ Error processing {file_path.name}: {e}")

    logger.info("Processing complete!")

if __name__ == '__main__':
    vault_path = '../AI_Employee_Vault'
    logger.info("🤖 AI Employee - Manual Inbox Processor")
    logger.info(f"📁 Vault: {vault_path}")
    logger.info("---")
    process_inbox_once(vault_path)
