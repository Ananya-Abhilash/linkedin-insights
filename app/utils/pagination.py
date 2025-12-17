def get_pagination_params(page: int, limit: int):
    if page < 1:
        page = 1

    if limit < 1:
        limit = 10

    skip = (page - 1) * limit
    return skip, limit
