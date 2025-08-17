

from kafka import KafkaProducer
import person_pb2
from models import PersonModel

TOPIC = "person-topic"

# Initialize Kafka Producer
producer = KafkaProducer(bootstrap_servers="localhost:9092")

# Create a Pydantic object
pydantic_person = PersonModel(name="Alice", age=25, city="Lahore")

# Convert Pydantic → Protobuf
person_proto = person_pb2.Person()
person_proto.name = pydantic_person.name
person_proto.age = pydantic_person.age
person_proto.city = pydantic_person.city

# Serialize Protobuf
serialized_data = person_proto.SerializeToString()

# Send message
producer.send(TOPIC, serialized_data)
producer.flush()

print(f"Produced (Pydantic → Protobuf): {pydantic_person}")
