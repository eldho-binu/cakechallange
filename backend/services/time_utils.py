"""
Time and Date Utilities for Indian Standard Time (IST - UTC+05:30)
Ensures all records, timestamps, logs, and displays strictly adhere to Indian Standard Time,
regardless of server host location (e.g. Vercel UTC).
"""
from datetime import datetime, timezone, timedelta

# Indian Standard Time (IST) offset is UTC + 5 hours 30 minutes
IST = timezone(timedelta(hours=5, minutes=30), name="IST")


def now_ist():
    """Returns the current timezone-aware datetime in Indian Standard Time (UTC+05:30)."""
    return datetime.now(IST)


def now_ist_str(format_str="%Y-%m-%d %H:%M:%S"):
    """Returns current IST datetime formatted as string."""
    return now_ist().strftime(format_str)


def today_ist_str():
    """Returns today's date in IST formatted as YYYY-MM-DD."""
    return now_ist().strftime("%Y-%m-%d")


def time_ist_str():
    """Returns current time in IST formatted as HH:MM:SS."""
    return now_ist().strftime("%H:%M:%S")


def serial_to_date_str(val):
    """
    Converts Google Sheets / Excel serial date numbers (e.g. 46355 or 46355.92)
    to standard IST date/datetime string YYYY-MM-DD or YYYY-MM-DD HH:MM:SS.
    Leaves other strings unchanged.
    """
    if not val:
        return ""
    s_val = str(val).strip()
    try:
        f = float(s_val)
        if 35000 <= f <= 65000:  # Valid date range (approx 1995 - 2077)
            dt = datetime(1899, 12, 30) + timedelta(days=f)
            if "." in s_val:
                return dt.strftime("%Y-%m-%d %H:%M:%S")
            return dt.strftime("%Y-%m-%d")
    except (ValueError, TypeError, OverflowError):
        pass
    return s_val
