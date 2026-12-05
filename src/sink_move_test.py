import asyncio
import pulsectl_asyncio
import pulsectl
from pulsectl import PulseIndexError
from pulsectl import PulseError
from application_groups import ApplicationGroups
from audioduct import Audioduct
from output_sink import OutputSink



async def test_function():
    test_output = await OutputSink.build()
    #sink_inputs = ApplicationGroups.get_sink_inputs_from_client_index(111)

    #pulse = await Audioduct.getInstance()

    #server_info = await pulse.server_info()
    #default_sink = server_info.default_sink_name

    #test_module = await pulse.module_load(
    #    "module-null-sink", 
    #    [
    #        "sink_name=test-sink-1", 
    #        "sink_properties=device.description=test-sink-1"
    #    ]
    #)

    #test_loopback_module = await pulse.module_load(
    #    "module-loopback", 
    #    [
    #        "source=test-sink-1.monitor",
    #        f"sink={default_sink}",
    #        "latency_msec=20"
    #    ]
    #)

    #test_null_sink = await pulse.get_sink_by_name("test-sink-1")

    #try:
    #    print(f"trying to grab sink {test_null_sink} ")
    #    for sink_input in sink_inputs:
    #        await pulse.sink_input_move(sink_input.index, test_null_sink.index)
    #        print(f"sink {test_null_sink.index} added")
    #        sink = next(s for s in await pulse.sink_list() if s.name == 'test-sink-1')
    #        await pulse.volume_set_all_chans(sink, 0.5)       # set to 50%
    #        for i in range(20):
    #            await pulse.volume_change_all_chans(sink, 0.05)       # increase by 5%
    #            await asyncio.sleep(0.25)
    #        await asyncio.sleep(10)
    #except PulseError as e:
    #    print(e)
    #    pass
    #finally:
    #    await pulse.module_unload(test_module)
    #    print(f"unloaded module {test_module}")
    #    await pulse.module_unload(test_loopback_module)
    #   print(f"unloaded module {test_loopback_module}")
