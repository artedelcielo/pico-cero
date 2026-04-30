import os

def check_missing():
    missing_file = 'final_missing_paths.txt'
    if not os.path.exists(missing_file):
        print("No missing paths file found.")
        return

    actual_missing = []
    with open(missing_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line: continue
            
            # Convert Windows path to Linux
            # C:\Users\OctoPC\diamond-adsense-venture\src\app\recetas\...
            linux_path = line.replace('\\', '/').split('src/app/recetas/')[-1]
            full_linux_path = os.path.join('src/app/recetas', linux_path)
            
            if not os.path.exists(full_linux_path):
                actual_missing.append(full_linux_path)
    
    print(f"Total entries in file: {sum(1 for _ in open(missing_file))}")
    print(f"Actual missing files on disk: {len(actual_missing)}")
    for m in actual_missing[:10]:
        print(f"MISSING: {m}")

if __name__ == "__main__":
    check_missing()
