"""Deterministic collection retry and scheduling policy."""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from typing import Callable, TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class RetryPolicy:
    max_attempts: int = 2
    base_delay_seconds: float = 1.0
    max_delay_seconds: float = 60.0
    retryable_statuses: tuple[int, ...] = (408, 425, 429, 500, 502, 503, 504)

    def __post_init__(self) -> None:
        if self.max_attempts < 1:
            raise ValueError("max_attempts must be at least 1")
        if self.base_delay_seconds < 0 or self.max_delay_seconds < self.base_delay_seconds:
            raise ValueError("retry delays are invalid")


def retryable_error(error: Exception, policy: RetryPolicy) -> bool:
    status = getattr(getattr(error, "response", None), "status_code", None)
    return status in policy.retryable_statuses or isinstance(error, (TimeoutError, ConnectionError))


def retry_delay(attempt: int, policy: RetryPolicy, retry_after: str | None = None) -> float:
    if retry_after:
        try:
            return max(0.0, min(float(retry_after), policy.max_delay_seconds))
        except ValueError:
            try:
                target = parsedate_to_datetime(retry_after)
                if target.tzinfo is None:
                    target = target.replace(tzinfo=timezone.utc)
                return max(0.0, min((target - datetime.now(timezone.utc)).total_seconds(), policy.max_delay_seconds))
            except (TypeError, ValueError, OverflowError):
                pass
    return min(policy.max_delay_seconds, policy.base_delay_seconds * (2 ** max(0, attempt - 1)))


def run_with_retries(operation: Callable[[], T], policy: RetryPolicy | None = None, sleep: Callable[[float], None] | None = None) -> T:
    policy = policy or RetryPolicy()
    sleep = sleep or __import__("time").sleep
    last_error: Exception | None = None
    for attempt in range(1, policy.max_attempts + 1):
        try:
            return operation()
        except Exception as error:
            last_error = error
            if attempt >= policy.max_attempts or not retryable_error(error, policy):
                raise
            response = getattr(error, "response", None)
            sleep(retry_delay(attempt, policy, getattr(response, "headers", {}).get("retry-after") if response else None))
    raise last_error  # pragma: no cover
