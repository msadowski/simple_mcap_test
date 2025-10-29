import json
from time import time_ns

from mcap.writer import Writer

# Create the MCAP file
with open("my_mcap.mcap", "wb") as stream:
    writer = Writer(stream)

    writer.start()

    # Register schema for sequential numbers
    schema_id = writer.register_schema(
        name="float_number",
        encoding="jsonschema",
        data=json.dumps(
            {
                "type": "object",
                "properties": {
                    "number": {
                        "type": "number",
                        "description": "Sequential number as float"
                    }
                },
            }
        ).encode(),
    )

    # Register channel
    channel_one = writer.register_channel(
        schema_id=schema_id,
        topic="channel_one",
        message_encoding="json",
    )

    channel_two = writer.register_channel(
        schema_id=schema_id,
        topic="channel_two",
        message_encoding="json",
    )

    # Write sequential numbers from 1 to 10
    for i in range(1, 11):
        writer.add_message(
            channel_id=channel_one,
            log_time=time_ns(),
            data=json.dumps({"number": float(i)}).encode("utf-8"),
            publish_time=time_ns(),
        )
        writer.add_message(
            channel_id=channel_two,
            log_time=time_ns(),
            data=json.dumps({"number": float(100+i)}).encode("utf-8"),
            publish_time=time_ns(),
        )
        print(f"Added number: {i}")

    writer.finish()

print("MCAP file 'my_mcap.mcap' created successfully with sequential numbers 1-10!")
