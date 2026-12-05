from audioduct import Audioduct
from pulsectl import PulseIndexError

class NullSink:
    _sink_name: str # this is the name of the sink that the loopback is feeding into
    _sink_description: str # this will pretty much always just be the name
    _sink_module_index: int | None = None # The object will exist before the index will be set, so we need to initialize this to None

    def __init__(self, sink_name: str, sink_description: str, sink_module_index: int | None = None):
        self._sink_name = sink_name
        self._sink_description = sink_description
        self._sink_module_index = sink_module_index

    async def adopt(self) -> bool:
        pulse = await Audioduct.getInstance()
        try:
            sink = await pulse.get_sink_by_name(self._sink_name)
        except PulseIndexError:
            return False
        try: # try to see if the module exists but is not a null sink, return True if it doesn't run into issues. Currently this will never run because I will never insert a module_index
            module = await pulse.module_info(self._sink_module_index)
            if module.name != 'module-null-sink':
                raise RuntimeError(f"{self._sink_name} exists but is not a null sink")
        finally:
            return True

    async def create(self):
        pulse = await Audioduct.getInstance()
        exists = await self.adopt()
        if not exists:
            await self.load()

    async def info(self):
        pulse = await Audioduct.getInstance()
        sink = await pulse.get_sink_by_name(f"{self._sink_name}")


    async def load(self):
        pulse = await Audioduct.getInstance()

        self._sink_module_index = await pulse.module_load(
            "module-null-sink", 
            [
                f"sink_name={self._sink_name}", 
                f"sink_properties=device.description={self._sink_name}"
            ]
        )
