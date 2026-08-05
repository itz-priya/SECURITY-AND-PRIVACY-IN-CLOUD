class AttributeAuthority:

    def get_attribute(self, user_id, attribute_name):

        # Simulated user attributes
        user_attributes = {
            'user1': {
                'role': 'Manager',
                'department': 'Sales'
            },
            'user2': {
                'role': 'Admin',
                'department': 'IT'
            }
        }

        if user_id in user_attributes:
            return user_attributes[user_id].get(attribute_name)

        return None


def check_access(user_id, resource_id, action):

    # Create Attribute Authority
    attribute_authority = AttributeAuthority()

    # Define access control policies
    access_control_policies = [
        {
            'role': 'Manager',
            'department': 'Sales',
            'resource': 'sales_data',
            'action': 'read'
        },
        {
            'role': 'Admin',
            'resource': 'admin_panel',
            'action': 'write'
        }
    ]

    # Get user attributes
    user_role = attribute_authority.get_attribute(
        user_id, 'role'
    )

    user_department = attribute_authority.get_attribute(
        user_id, 'department'
    )

    # Check access policies
    for policy in access_control_policies:

        if (policy['resource'] == resource_id
                and policy['action'] == action):

            role_match = (
                policy.get('role') is None
                or policy['role'] == user_role
            )

            department_match = (
                policy.get('department') is None
                or policy['department'] == user_department
            )

            if role_match and department_match:
                return True

    return False


# Check whether user1 can read sales data
can_read = check_access(
    'user1',
    'sales_data',
    'read'
)

print('User can read:', can_read)