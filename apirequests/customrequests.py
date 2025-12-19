def custom_get(location: str, auth: str = None):

    headers = {}
    if not auth:
        return None

    response = __custom_get(location, auth=auth)
    return response


def __custom_get(location: str, auth: str = None):
    # Internal use only
    response_message = ''
    response_status = 500

    if auth:
        response_message = f'Retrieved data from "{location}" with auth "{auth}"'
        response_status = 200
    else:
        response_message = None
        response_status = 401

    response = {
        'status': response_status,
        'message': response_message
    }

    return response