"""Progress reported while waiting for a review to finish."""

from __future__ import annotations

from dataclasses import dataclass

from ._generated.models.run_progress import RunProgress


@dataclass(frozen=True)
class ReviewProgress:
    """One nonterminal status check made by ``wait_for_review``.

    Attributes:
        status: The review's lifecycle status from this check.
        run_progress: Where the review's runs stand, or None if the server
            omits the field or returns null.
        elapsed: Seconds since the wait started.
        remaining: Seconds left before the wait times out.
        poll_count: Status checks made so far, starting at 1.
    """

    status: str
    run_progress: RunProgress | None
    elapsed: float
    remaining: float
    poll_count: int
