#!/usr/bin/env python3
"""Script to view and analyze request/response logs."""

import json
import sys
from datetime import datetime
from pathlib import Path

# Add the project root to the path
sys.path.append(str(Path(__file__).parent.parent))

from src.utils.request_logger import request_logger


def print_log_entry(log_entry, show_full_content=False):
    """Print a formatted log entry."""
    print(f"\n{'='*80}")
    print(f"[{log_entry.level}] {log_entry.timestamp}")
    print(f"Session: {log_entry.session_id}")
    print(f"Component: {log_entry.component} :: {log_entry.request_type}")
    
    if log_entry.processing_time_ms:
        print(f"Processing Time: {log_entry.processing_time_ms:.2f}ms")
    
    if log_entry.error:
        print(f"ERROR: {log_entry.error}")
    
    print(f"\nRequest Data:")
    request_preview = json.dumps(log_entry.request_data, indent=2)
    if not show_full_content and len(request_preview) > 500:
        print(request_preview[:500] + "... (truncated)")
    else:
        print(request_preview)
    
    if log_entry.response_data:
        print(f"\nResponse Data:")
        response_preview = json.dumps(log_entry.response_data, indent=2)
        if not show_full_content and len(response_preview) > 500:
            print(response_preview[:500] + "... (truncated)")
        else:
            print(response_preview)
    
    if log_entry.metadata:
        print(f"\nMetadata: {json.dumps(log_entry.metadata, indent=2)}")


def main():
    """Main function to view logs."""
    import argparse
    
    parser = argparse.ArgumentParser(description="View request/response logs")
    parser.add_argument("--session", help="View logs for a specific session ID")
    parser.add_argument("--hours", type=int, default=24, help="View logs from last N hours (default: 24)")
    parser.add_argument("--full", action="store_true", help="Show full content (don't truncate)")
    parser.add_argument("--level", help="Filter by log level (USER_REQUEST, API_CALL, PROCESSING_STEP, etc.)")
    parser.add_argument("--component", help="Filter by component name")
    
    args = parser.parse_args()
    
    if args.session:
        print(f"Loading logs for session: {args.session}")
        logs = request_logger.get_session_logs(args.session)
    else:
        print(f"Loading logs from last {args.hours} hours...")
        logs = request_logger.get_recent_logs(args.hours)
    
    # Filter logs
    if args.level:
        logs = [log for log in logs if log.level == args.level.upper()]
    
    if args.component:
        logs = [log for log in logs if args.component.lower() in log.component.lower()]
    
    print(f"Found {len(logs)} log entries")
    
    if not logs:
        print("No logs found matching criteria.")
        return
    
    # Group by session for better organization
    sessions = {}
    for log in logs:
        if log.session_id not in sessions:
            sessions[log.session_id] = []
        sessions[log.session_id].append(log)
    
    for session_id, session_logs in sessions.items():
        print(f"\n{'#'*100}")
        print(f"SESSION: {session_id} ({len(session_logs)} entries)")
        print(f"{'#'*100}")
        
        for log_entry in session_logs:
            print_log_entry(log_entry, args.full)
        
        print(f"\n{'#'*100}")
        print(f"END SESSION: {session_id}")
        print(f"{'#'*100}")


if __name__ == "__main__":
    main()
