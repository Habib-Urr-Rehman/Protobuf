

from kafka import KafkaConsumer
import person_pb2
from models import PersonModel

TOPIC = "person-topic"

# Initialize Kafka Consumer
consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    # enable_auto_commit=True,
    group_id="protobuf-group"
)

print("Listening for messages...")

for msg in consumer:
    # Deserialize Protobuf
    person_proto = person_pb2.Person()
    person_proto.ParseFromString(msg.value)

    # Convert Protobuf → Pydantic
    pydantic_person = PersonModel(
        name=person_proto.name,
        age=person_proto.age,
        city=person_proto.city
    )

    print(f"✅ Received Pydantic: {pydantic_person}")

    # If you also want to show fields via descriptors
    for field in person_proto.DESCRIPTOR.fields:
        value = getattr(person_proto, field.name)
        print(f"  {field.name} = {value}")
