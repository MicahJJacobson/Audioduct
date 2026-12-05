from audioduct import Audioduct
from dataclasses import dataclass

@dataclass
class Loopback:
    _label: str # this will be the {sink_name}-loopback
    _source_sink_name: str # this is the name of the source audio that feeds into it
    _sink_name: str # this is the name of the sink that the loopback is feeding into
    _loopback_module_index: int | None = None # The object will exist before the index will be set, so we need to initialize this to None

    def __init__(self, label: str, source_sink_name: str, sink_name: str, loopback_module_index: int | None = None):
        self._label = label
        self._source_sink_name = source_sink_name
        self._sink_name = sink_name
        self._loopback_module_index = loopback_module_index
    
    async def load(self):
        pulse = await Audioduct.getInstance()

        self._loopback_module_index = await pulse.module_load(
            "module-loopback", 
            [
                f"source={self._source_sink_name}",
                f"sink={self._sink_name}",
                f"sink_input_properties=media.name={self._label}",
                f"source_output_properties=media.name={self._label}",
                "latency_msec=20",
                "sink_dont_move=true",
                "source_dont_move=true"
            ]
        )

    async def unload(self):
        if self._loopback_module_index is not None:
            await pulse.module_unload(self._loopback_module_index)
            self._loopback_module_index = None

    async def create(self):
        await self.load()

