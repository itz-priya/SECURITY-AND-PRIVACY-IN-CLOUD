# Define RBAC roles and associated permissions
roles = {
    'admin': ['read', 'write', 'delete'],
    'developer': ['read', 'write'],
    'end_user': ['read']
}

# Define user roles
user_roles = {
    'user1@example.com': 'admin',
    'user2@example.com': 'developer',
    'user3@example.com': 'end_user'
}

# Logged-in user
logged_in_user_email = 'user1@example.com'


# Check access based on user's role
def check_access(permission):
    if logged_in_user_email in user_roles:
        user_role = user_roles[logged_in_user_email]

        if permission in roles[user_role]:
            return True

    return False


# Check whether the user can write
can_write = check_access('write')

print('User can write:', can_write)