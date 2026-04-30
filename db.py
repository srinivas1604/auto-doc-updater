approved_changes = []

def save_approval(data):
    approved_changes.append(data)

def get_approvals():
    return approved_changes