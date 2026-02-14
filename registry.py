ENDPOINT_REGISTRY = {}

def register_endpoint(group, endpoint):
    if group not in ENDPOINT_REGISTRY:
        ENDPOINT_REGISTRY[group] = []

    ENDPOINT_REGISTRY[group].append(endpoint)
