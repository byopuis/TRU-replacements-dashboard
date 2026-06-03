import re

def parse_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    data=[]

    site =None
    visited= False
    completed = 0
    pending = 0

    def save():
        if site:
            total = completed + pending
            progress = (completed / total) * 100 if total > 0 else 0

            data.append({
                'Site': site,
                'Visited': visited,
                'Completed': completed,
                'Pending': pending,
                'Total': total,
                'Progress %': round(progress, 2)
            })

    for line in lines:
        line =line.strip()

        if not line:
            continue

        #Detect site

        if "not visited" in line.lower():
            save()
            site = line.replace("- not visited", "").strip()
            visited = False
            completed = 0
            pending = 0
            save()
            site = None
            continue

        if not line.startswith("✔") and not line.startswith("❏") and not line.startswith(" "):
            save()
            site = line
            visited = True
            completed = 0
            pending = 0
            continue

        # ignore subtasks indentation levels but still count symbols
        if "✔" in line:
            completed += 1
        elif "❏" in line:
            pending += 1

    save()
    return data