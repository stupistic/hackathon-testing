def find_duplicate_emails(users: list[dict]) -> list[str]:
    """Identify duplicate emails in a user list.

    Uses a single O(n) pass with a set instead of comparing every user to
    every other user (O(n^2)), which starts to matter once the user table
    grows past a few thousand rows.
    """
    seen: set[str] = set()
    duplicates: list[str] = []
    for user in users:
        email = user["email"]
        if email in seen:
            duplicates.append(email)
        else:
            seen.add(email)
    return duplicates
