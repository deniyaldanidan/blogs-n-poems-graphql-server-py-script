def success_obj_logger_dec(base_fn):
    def wrapper(*args, **kwargs):
        result = base_fn(*args, **kwargs)
        # print(result)
        # print(base_fn.__name__)
        print(
            f"{result["username"]} : {base_fn.__name__} succeeded with message : {result["message"]}"
        )
        # return base_fn(*args, **kwargs)

    return wrapper
