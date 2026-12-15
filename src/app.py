

from typing import Self

from pulsectl_asyncio import PulseAsync

from pulse_builder import PulseBuilder


class App:
    def __init__(self, pulse: PulseAsync, groups = None):
        self.pulse = pulse
        self.groups = groups

    @classmethod
    async def create(cls, groups = None) -> Self:
        pulse: PulseAsync = await PulseBuilder.create()
        return cls(pulse, groups)
