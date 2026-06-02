COMMAND_TO_TYPE = {
    "/lesson": "lesson",
    "/speak": "speak",
    "/write": "write",
    "/read": "read",
    "/listen": "listen",
    "/vocab": "vocab",
    "/grammar": "grammar",
}


def get_session_type(command):
    return COMMAND_TO_TYPE.get(command)


def is_session_command(command):
    return command in COMMAND_TO_TYPE
