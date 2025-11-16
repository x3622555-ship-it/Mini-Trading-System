class FixParser:
    def __init__(self):
        self.messages = []

    def parse(self, msg):
        sep = "|" if "|" in msg else "\x01"
        fix_dict = {}
        for field in msg.split(sep):
            if "=" in field:
                tag, val = field.split("=", 1)
                fix_dict[tag] = val

        if "55" not in fix_dict:
            raise ValueError("Missing required tag 55")

        self.messages.append(fix_dict)
        return fix_dict
