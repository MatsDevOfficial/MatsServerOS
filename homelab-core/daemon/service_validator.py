class ServiceValidationError(Exception):
    pass


def validate_service(service):
    if "name" not in service or not isinstance(service["name"], str):
        raise ServiceValidationError("Service must have a string 'name'")

    if "image" not in service or not isinstance(service["image"], str):
        raise ServiceValidationError(
            f"Service '{service.get('name', '?')}' missing 'image'"
        )

    if "ports" in service:
        if not isinstance(service["ports"], list):
            raise ServiceValidationError(
                f"Service '{service['name']}': ports must be a list"
            )

    if "env" in service:
        if not isinstance(service["env"], dict):
            raise ServiceValidationError(
                f"Service '{service['name']}': env must be a dict"
            )

    if "restart_policy" in service:
        rp = service["restart_policy"]
        if not isinstance(rp, dict):
            raise ServiceValidationError(
                f"Service '{service['name']}': restart_policy must be a dict"
            )

        if "max_restarts" in rp:
            if not isinstance(rp["max_restarts"], int) or rp["max_restarts"] < 0:
                raise ServiceValidationError(
                    f"Service '{service['name']}': max_restarts must be >= 0"
                )
