"""Request/Response logging system for comprehensive API and processing tracking."""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, asdict
from enum import Enum

from config.config import Config
from src.utils.logger import get_logger


class LogLevel(Enum):
    """Log levels for different types of events."""
    USER_REQUEST = "USER_REQUEST"
    API_CALL = "API_CALL"
    PROCESSING_STEP = "PROCESSING_STEP"
    ERROR = "ERROR"
    FINAL_RESPONSE = "FINAL_RESPONSE"


@dataclass
class RequestResponseLog:
    """Data structure for request/response log entries."""
    timestamp: str
    session_id: str
    level: str
    component: str
    request_type: str
    request_data: Dict[str, Any]
    response_data: Optional[Dict[str, Any]] = None
    processing_time_ms: Optional[float] = None
    error: Optional[str] = None
    metadata: Dict[str, Any] = None

    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


class RequestResponseLogger:
    """Comprehensive logger for request/response tracking."""
    
    def __init__(self):
        self.logger = get_logger(__name__)
        self.logs_dir = Path(Config.SEARCH_CACHE_DIR) / "request_logs"
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        self.current_session_id = None
        
    def start_session(self, user_query: str) -> str:
        """Start a new logging session for a user request."""
        timestamp = datetime.now()
        session_id = f"session_{timestamp.strftime('%Y%m%d_%H%M%S_%f')[:-3]}"
        self.current_session_id = session_id
        
        # Log the user request
        self.log_request_response(
            level=LogLevel.USER_REQUEST,
            component="MultiRoundSearchEngine",
            request_type="user_query",
            request_data={"query": user_query},
            session_id=session_id
        )
        
        return session_id
    
    def log_request_response(
        self,
        level: LogLevel,
        component: str,
        request_type: str,
        request_data: Dict[str, Any],
        response_data: Optional[Dict[str, Any]] = None,
        processing_time_ms: Optional[float] = None,
        error: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
        session_id: Optional[str] = None
    ) -> None:
        """Log a request/response pair."""
        
        if session_id is None:
            session_id = self.current_session_id or "no_session"
            
        log_entry = RequestResponseLog(
            timestamp=datetime.now().isoformat(),
            session_id=session_id,
            level=level.value,
            component=component,
            request_type=request_type,
            request_data=self._sanitize_data(request_data),
            response_data=self._sanitize_data(response_data) if response_data else None,
            processing_time_ms=processing_time_ms,
            error=error,
            metadata=metadata or {}
        )
        
        # Save to file
        self._save_log_entry(log_entry)
        
        # Also log to standard logger for immediate visibility
        log_message = f"[{level.value}] {component}::{request_type}"
        if processing_time_ms:
            log_message += f" ({processing_time_ms:.2f}ms)"
        if error:
            log_message += f" ERROR: {error}"
            
        self.logger.info(log_message)
    
    def log_api_call(
        self,
        service: str,
        endpoint: str,
        request_data: Dict[str, Any],
        response_data: Optional[Dict[str, Any]] = None,
        processing_time_ms: Optional[float] = None,
        error: Optional[str] = None
    ) -> None:
        """Log an API call (OpenRouter, Tavily, etc.)."""
        self.log_request_response(
            level=LogLevel.API_CALL,
            component=service,
            request_type=endpoint,
            request_data=request_data,
            response_data=response_data,
            processing_time_ms=processing_time_ms,
            error=error
        )
    
    def log_processing_step(
        self,
        component: str,
        step_name: str,
        input_data: Dict[str, Any],
        output_data: Optional[Dict[str, Any]] = None,
        processing_time_ms: Optional[float] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> None:
        """Log a processing step (keyword generation, search, etc.)."""
        self.log_request_response(
            level=LogLevel.PROCESSING_STEP,
            component=component,
            request_type=step_name,
            request_data=input_data,
            response_data=output_data,
            processing_time_ms=processing_time_ms,
            metadata=metadata
        )
    
    def log_final_response(
        self,
        user_query: str,
        final_response: str,
        total_processing_time_ms: float,
        metadata: Optional[Dict[str, Any]] = None
    ) -> None:
        """Log the final response to user."""
        self.log_request_response(
            level=LogLevel.FINAL_RESPONSE,
            component="MultiRoundSearchEngine",
            request_type="final_response",
            request_data={"user_query": user_query},
            response_data={"response": final_response},
            processing_time_ms=total_processing_time_ms,
            metadata=metadata
        )
    
    def _sanitize_data(self, data: Any) -> Any:
        """Sanitize data to remove sensitive information and ensure JSON serializable."""
        if data is None:
            return None
            
        if isinstance(data, dict):
            sanitized = {}
            for key, value in data.items():
                # Hide API keys and sensitive data
                if any(sensitive in key.lower() for sensitive in ['api_key', 'password', 'token', 'secret']):
                    sanitized[key] = f"***{str(value)[-4:]}" if value else "***"
                else:
                    sanitized[key] = self._sanitize_data(value)
            return sanitized
        elif isinstance(data, list):
            return [self._sanitize_data(item) for item in data]
        elif isinstance(data, (str, int, float, bool)) or data is None:
            return data
        else:
            # Convert other types to string representation
            return str(data)
    
    def _save_log_entry(self, log_entry: RequestResponseLog) -> None:
        """Save log entry to file."""
        try:
            # Create daily log file
            date_str = datetime.now().strftime('%Y-%m-%d')
            log_file = self.logs_dir / f"requests_{date_str}.jsonl"
            
            # Append log entry as JSON line
            with open(log_file, 'a', encoding='utf-8') as f:
                json.dump(asdict(log_entry), f, ensure_ascii=False)
                f.write('\n')
                
        except Exception as e:
            self.logger.error(f"Failed to save log entry: {str(e)}")
    
    def get_session_logs(self, session_id: str) -> List[RequestResponseLog]:
        """Retrieve all logs for a specific session."""
        logs = []
        
        # Search through recent log files (last 7 days)
        for i in range(7):
            date = datetime.now().date() - timedelta(days=i)
            log_file = self.logs_dir / f"requests_{date.strftime('%Y-%m-%d')}.jsonl"
            
            if log_file.exists():
                try:
                    with open(log_file, 'r', encoding='utf-8') as f:
                        for line in f:
                            if line.strip():
                                log_data = json.loads(line)
                                if log_data.get('session_id') == session_id:
                                    logs.append(RequestResponseLog(**log_data))
                except Exception as e:
                    self.logger.error(f"Error reading log file {log_file}: {str(e)}")
        
        return sorted(logs, key=lambda x: x.timestamp)
    
    def get_recent_logs(self, hours: int = 24) -> List[RequestResponseLog]:
        """Get logs from the last N hours."""
        cutoff_time = datetime.now() - timedelta(hours=hours)
        logs = []
        
        # Check recent log files
        for i in range(2):  # Check today and yesterday
            date = datetime.now().date() - timedelta(days=i)
            log_file = self.logs_dir / f"requests_{date.strftime('%Y-%m-%d')}.jsonl"
            
            if log_file.exists():
                try:
                    with open(log_file, 'r', encoding='utf-8') as f:
                        for line in f:
                            if line.strip():
                                log_data = json.loads(line)
                                log_time = datetime.fromisoformat(log_data['timestamp'])
                                if log_time >= cutoff_time:
                                    logs.append(RequestResponseLog(**log_data))
                except Exception as e:
                    self.logger.error(f"Error reading log file {log_file}: {str(e)}")
        
        return sorted(logs, key=lambda x: x.timestamp, reverse=True)


# Global logger instance
request_logger = RequestResponseLogger()
