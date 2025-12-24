import yaml
from pathlib import Path

from service_validator import validate_service, ServiceValidationError


def load_services(path="services"):
    services = []

    for file in Path(path).glob("*.yaml"):
        with open(file, "r") as f:
            data = yaml.safe_load(f)

            try:
                validate_service(data)
            except ServiceValidationError as e:
                raise RuntimeError(
                    f"Invalid service definition in {file.name}: {e}"
                )

            data["_file"] = file.name
            services.append(data)

    return services
