"""The contract every queue backend implements."""

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Delivery:
    body: str


class Queue(Protocol):
    def push(self, body: str) -> None:
        """Append a message."""

    def pop(self, timeout: float) -> Delivery | None:
        """Take the next message, waiting up to `timeout` seconds.

        The message stays reserved until `ack` or `fail` is called.
        """

    def ack(self, delivery: Delivery) -> None:
        """The message was handled; forget it."""

    def fail(self, delivery: Delivery) -> None:
        """The message cannot be handled; park it in the dead-letter list."""

    def recover(self) -> int:
        """Put back messages a previous run reserved and never settled."""

    def close(self) -> None:
        """Release the backend's resources."""
