#!/usr/bin/env python3

import os, re, shutil, sys
from datetime import datetime


SESSION_TYPES = ["lesson", "speak", "write", "read", "listen", "vocab", "grammar"]
SESSION_RE = re.compile(r"\d{4}-\d{2}-\d{2}-(" + "|".join(SESSION_TYPES) + r")-(\d+)")


def get_next_session_number(sessions_dir, session_type):
    if not os.path.isdir(sessions_dir):
        return 1

    max_num = 0
    for entry in os.listdir(sessions_dir):
        m = SESSION_RE.match(entry)
        if m and m.group(1) == session_type:
            num = int(m.group(2))
            if num > max_num:
                max_num = num
    return max_num + 1


def create_session_folder(sessions_dir, template_dir, session_type):
    if session_type not in SESSION_TYPES:
        raise ValueError(f"Unknown session type: {session_type}. Valid: {SESSION_TYPES}")

    num = get_next_session_number(sessions_dir, session_type)
    today = datetime.now().strftime("%Y-%m-%d")
    folder_name = f"{today}-{session_type}-{num:02d}"
    session_path = os.path.join(sessions_dir, folder_name)

    os.makedirs(session_path, exist_ok=True)

    if os.path.isdir(template_dir):
        for filename in os.listdir(template_dir):
            src = os.path.join(template_dir, filename)
            if os.path.isfile(src):
                shutil.copy2(src, os.path.join(session_path, filename))

    print(f"Created session folder: {folder_name}")
    return folder_name


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/create_session.py <type>")
        print(f"Types: {', '.join(SESSION_TYPES)}")
        sys.exit(1)

    session_type = sys.argv[1]
    sessions_dir = "sessions"
    template_dir = "sessions/_template"

    folder_name = create_session_folder(sessions_dir, template_dir, session_type)
    print(f"Session ready at: {sessions_dir}/{folder_name}")


if __name__ == "__main__":
    main()
