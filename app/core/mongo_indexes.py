def create_indexes(db):
    """
    Create MongoDB indexes for performance.
    Should be called once at app startup.
    """

    # Pages
    db.pages.create_index("linkedin_page_id", unique=True)
    db.pages.create_index("name")
    db.pages.create_index("industry")
    db.pages.create_index("followers_count")

    # Posts
    db.posts.create_index("page_id")
    db.posts.create_index("posted_at")

    # Comments
    db.comments.create_index("post_id")
    db.comments.create_index("created_at")

    # Employees
    db.employees.create_index("page_id")
