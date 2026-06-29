from dataclasses import dataclass, field

from constants.actions import Action


@dataclass(slots=True)
class Intent:

    action: Action

    params: dict = field(default_factory=dict)