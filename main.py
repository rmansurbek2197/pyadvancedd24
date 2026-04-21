from jsonschema import validate
import json

class JsonSchemaValidator:
    def __init__(self, schema):
        self.schema = schema

    def validate(self, data):
        try:
            validate(instance=data, schema=self.schema)
            return True
        except Exception as e:
            return str(e)

schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer"}
    },
    "required": ["name", "age"]
}

validator = JsonSchemaValidator(schema)

data1 = {"name": "John", "age": 30}
data2 = {"name": "Alice"}
data3 = {"name": "Bob", "age": "25"}

print(validator.validate(data1))
print(validator.validate(data2))
print(validator.validate(data3))

def custom_validator(schema, data):
    if schema["type"] != "object":
        return "Invalid schema type"
    for key in schema["properties"]:
        if key not in data:
            return f"Missing required key: {key}"
        if schema["properties"][key]["type"] == "string" and not isinstance(data[key], str):
            return f"Invalid type for key: {key}"
        if schema["properties"][key]["type"] == "integer" and not isinstance(data[key], int):
            return f"Invalid type for key: {key}"
    return True

schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer"}
    }
}

data1 = {"name": "John", "age": 30}
data2 = {"name": "Alice", "age": "25"}

print(custom_validator(schema, data1))
print(custom_validator(schema, data2))

class AdvancedJsonSchemaValidator:
    def __init__(self, schema):
        self.schema = schema

    def validate(self, data):
        if self.schema["type"] != "object":
            return "Invalid schema type"
        for key in self.schema["properties"]:
            if key not in data:
                return f"Missing required key: {key}"
            if self.schema["properties"][key]["type"] == "string" and not isinstance(data[key], str):
                return f"Invalid type for key: {key}"
            if self.schema["properties"][key]["type"] == "integer" and not isinstance(data[key], int):
                return f"Invalid type for key: {key}"
        return True

schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer"}
    }
}

validator = AdvancedJsonSchemaValidator(schema)

data1 = {"name": "John", "age": 30}
data2 = {"name": "Alice", "age": "25"}

print(validator.validate(data1))
print(validator.validate(data2))

def recursive_validate(schema, data):
    if schema["type"] == "object":
        for key in schema["properties"]:
            if key not in data:
                return f"Missing required key: {key}"
            if schema["properties"][key]["type"] == "string" and not isinstance(data[key], str):
                return f"Invalid type for key: {key}"
            if schema["properties"][key]["type"] == "integer" and not isinstance(data[key], int):
                return f"Invalid type for key: {key}"
            if "properties" in schema["properties"][key]:
                return recursive_validate(schema["properties"][key], data[key])
    return True

schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer"},
        "address": {
            "type": "object",
            "properties": {
                "street": {"type": "string"},
                "city": {"type": "string"}
            }
        }
    }
}

data1 = {"name": "John", "age": 30, "address": {"street": "123 Main St", "city": "Anytown"}}
data2 = {"name": "Alice", "age": "25", "address": {"street": "456 Elm St", "city": "Othertown"}}

print(recursive_validate(schema, data1))
print(recursive_validate(schema, data2))