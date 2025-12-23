import yaml
from pathlib import Path

def load_services(path="services"):
    services=[]
    for file in Path(path).glob("*.yaml"):
        with open(file) as f:
            data=yaml.safe_load(f)
            services.append(data)
    return services