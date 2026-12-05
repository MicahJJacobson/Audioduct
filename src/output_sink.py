import asyncio
from audioduct import Audioduct
from loopback import Loopback
from null_sink import NullSink
from pulsectl import PulseSinkInputInfo

class OutputSink:

    _count: int = 0

    _loopback: Loopback
    _sink: NullSink

    def __init__(self, loopback: Loopback, sink: NullSink):

        #already_exists = OutputSinks.check_if_name_exists(f"{sink_name}")

        self._loopback = loopback
        self._sink = sink


    @classmethod
    async def build(cls, sink_name: str | None = None, sink_inputs: list[PulseSinkInputInfo] = None) -> OutputSink:
        pulse = await Audioduct.getInstance()

        if sink_name is None:
            sink_name = f"sink-{OutputSink._count}"


        server_info = await pulse.server_info()
        default_sink_name = server_info.default_sink_name

        sink = NullSink(
           f"{sink_name}",
           f"{sink_name}",
        )
        
        loopback = Loopback(
            f"{sink_name}-loopback",
            f"{sink_name}.monitor",
            f"{default_sink_name}",
        ) 

        try:
            await sink.create()
            print(f"sink {sink_name} created")
            await loopback.create()
            print(f"loopback {sink_name}-loopback created")

            sink = await pulse.get_sink_by_name(sink_name)
            await pulse.volume_set_all_chans(sink, 0)       # set to 50%
        except:
            # add the destroy stuff here
            print(f"an error occurred while creating sink {sink_name}")

        #ansink = await pulse.get_sink_by_name(f"{sink_name}") # don't remember why I added this, maybe to test it
        
        OutputSink._count += 1

        return cls(loopback, sink)

    async def add_to_sink(self, sink_inputs: list[PulseSinkInputInfo]):
        pulse = await Audioduct.getInstance()
        sink = await pulse.get_sink_by_name(self.NullSink.sink_name)

        for sink_input in sink_inputs:
            await pulse.sink_input_move(sink_input.index, sink.index)
