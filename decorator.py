from .registry import register_endpoint

def auto_group(group_name):
    def decorator(view_class):
        endpoint_name = view_class.__name__
        register_endpoint(group_name, endpoint_name)
        return view_class
    return decorator
