#!/usr/bin/env python
"""
Database Backup Script
Backs up the SQLite database with a timestamped filename.

Usage:
    python scripts/backup_db.py
"""

import os
import shutil
import sys
from datetime import datetime

# Ensure we can import from parent directory
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def backup_database():
    """Create a timestamped backup of the SQLite database."""
    # Define paths
    db_path = os.path.join("instance", "students.db")
    backup_dir = "backups"
    
    # Validate database exists
    if not os.path.exists(db_path):
        print(f"Error: Database file not found at {db_path}")
        return False
    
    # Create backups directory if it doesn't exist
    if not os.path.exists(backup_dir):
        try:
            os.makedirs(backup_dir)
            print(f"Created backup directory: {backup_dir}")
        except OSError as e:
            print(f"Error creating backup directory: {e}")
            return False
    
    # Generate timestamped backup filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"students_backup_{timestamp}.db"
    backup_path = os.path.join(backup_dir, backup_filename)
    
    # Perform the backup
    try:
        shutil.copy2(db_path, backup_path)
        file_size = os.path.getsize(backup_path)
        print(f"✓ Backup created successfully")
        print(f"  Location: {backup_path}")
        print(f"  Size: {file_size:,} bytes")
        return True
    except IOError as e:
        print(f"Error backing up database: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error during backup: {e}")
        return False


if __name__ == "__main__":
    success = backup_database()
    sys.exit(0 if success else 1)
