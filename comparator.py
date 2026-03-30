import difflib

def compare_files(file1, file2):
    with open(file1, "r") as f1, open(file2, "r") as f2:
        lines1 = f1.readlines()
        lines2 = f2.readlines()

    matcher = difflib.SequenceMatcher(None, lines1, lines2)
    differences = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():

        # MODIFIED (replace)
        if tag == "replace":
            for i in range(max(i2 - i1, j2 - j1)):
                line1 = lines1[i1 + i].strip() if i1 + i < i2 else ""
                line2 = lines2[j1 + i].strip() if j1 + i < j2 else ""

                differences.append({
                    "line": i1 + i + 1,
                    "type": "modified",
                    "from": line1,
                    "to": line2
                })

        # REMOVED
        elif tag == "delete":
            for i in range(i1, i2):
                differences.append({
                    "line": i + 1,
                    "type": "removed",
                    "content": lines1[i].strip()
                })

        # ADDED
        elif tag == "insert":
            for j in range(j1, j2):
                differences.append({
                    "line": j + 1,
                    "type": "added",
                    "content": lines2[j].strip()
                })

        # equal → ignorar

    return differences