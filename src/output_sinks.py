from output_sink import OutputSink

class OutputSinks:

    _output_sinks: OutputSink = dict[str, OutputSink] # the string is the name of the null_sink and the OutputSink is the OutputSink object

    def __init__(self):
        raise RuntimeError("Call OutputSinks.get_output_sinks() instead of the constructor")

    @classmethod
    def get_output_sinks(cls):
        return cls._output_sinks

    @classmethod
    def add_output_sink(cls, sink_name: str, output_sink: OutputSink):
        cls._output_sinks[sink_name] = output_sink

