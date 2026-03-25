import os
from collections import defaultdict

ROOT_FOLDER = r"C:\Automate test\stored programs"
DRY_RUN = True  # Change to False when ready

def collect_all_files(root_folder):
    all_files = []
    for root, dirs, files in os.walk(root_folder):
        for file in files:
            all_files.append(os.path.join(root, file))
    return all_files

def collect_duplicate_names(file_paths):
    grouped = defaultdict(list)
    for path in file_paths:
        file_name = os.path.basename(path)
        grouped[file_name].append(path)
    return {name: paths for name, paths in grouped.items() if len(paths) > 1}

def get_global_versioned_name(file_name, version):
    base_name, extension = os.path.splitext(file_name)
    return f"{base_name}_v{version}{extension}"

def rename_duplicate_files(duplicates):
    print("\n--- RENAMING EXACT DUPLICATE FILE NAMES ---")
    rename_count = 0

    for file_name, paths in duplicates.items():
        print(f"\nDuplicate filename found: {file_name}")

        for i, old_path in enumerate(paths):
            print(f"  Found: {old_path}")

            if i == 0:
                print("   -> Keep original")
                continue

            folder = os.path.dirname(old_path)
            new_name = get_global_versioned_name(file_name, i + 1)
            new_path = os.path.join(folder, new_name)

            while os.path.exists(new_path):
                i += 1
                new_name = get_global_versioned_name(file_name, i + 1)
                new_path = os.path.join(folder, new_name)

            print(f"   -> Rename to: {new_name}")

            if not DRY_RUN:
                os.rename(old_path, new_path)

            rename_count += 1

    return rename_count

def remove_empty_folders(root_folder):
    print("\n--- REMOVING EMPTY FOLDERS ---")
    removed_count = 0

    for root, dirs, files in os.walk(root_folder, topdown=False):
        try:
            if not os.listdir(root):
                print(f"Empty folder: {root}")
                if not DRY_RUN:
                    os.rmdir(root)
                removed_count += 1
        except Exception as e:
            print(f"Could not remove folder: {root}")
            print(f"Reason: {e}")

    return removed_count

def main():
    print("Starting data cleaning...")
    print(f"Root folder: {ROOT_FOLDER}")
    print(f"Dry run mode: {DRY_RUN}")

    if not os.path.exists(ROOT_FOLDER):
        print("Root folder does not exist.")
        return

    all_files = collect_all_files(ROOT_FOLDER)
    print(f"\nTotal files found: {len(all_files)}")

    duplicates = collect_duplicate_names(all_files)
    print(f"Duplicate filename groups found: {len(duplicates)}")

    renamed = rename_duplicate_files(duplicates)
    removed = remove_empty_folders(ROOT_FOLDER)

    print("\n--- SUMMARY ---")
    print(f"Duplicate groups found: {len(duplicates)}")
    print(f"Files renamed: {renamed}")
    print(f"Empty folders removed: {removed}")

    if DRY_RUN:
        print("\nNo changes made because DRY_RUN = True")
        print("If preview looks correct, change DRY_RUN to False and run again.")

if __name__ == "__main__":
    main()
    
    