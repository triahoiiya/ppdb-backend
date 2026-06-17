"""
Utility functions for API responses
"""

def success_response(data=None, message="Success"):
    """
    Standard success response format
    """
    response = {
        "success": True,
        "message": message
    }
    if data is not None:
        response["data"] = data
    return response


def error_response(message="Error", status_code=400):
    """
    Standard error response format
    """
    return {
        "success": False,
        "message": message,
        "status_code": status_code
    }
