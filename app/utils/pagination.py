def get_pagination_params(page: int, limit: int):
    """
    Calculate MongoDB skip and limit values.

    Args:
        page (int): Page number (1-based)
        limit (int): Number of items per page

    Returns:
        tuple: (skip, limit)
    """
    if page < 1:
        page = 1

    if limit < 1:
        limit = 10

    skip = (page - 1) * limit
    return skip, limit
