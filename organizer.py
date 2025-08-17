"""
Folder Organizer Script #docstring(OT)
-----------------------
Author: Taraka Sai
Date: 2025-08-08

Description:
    This script organizes files in a given folder into subfolders based on file type.

Goals:
    1. Ask the user for the folder path.
    2. Check if the folder exists.
    3. Get all files from that folder.
    4. Identify the type of each file (image, document, etc.).
    5. Create category folders if they don’t exist.
    6. Move files into the category folder.
    7. Print a summary of what was moved.
"""
# Step 1: Ask the user for the folder path #pseudocode(OT)
# Step 2: Check if the path exists, if not, exit the program
# Step 3: Get a list of all files in the folder
# Step 4: Define categories and their file extensions
# Step 5: For each file:
#           - Identify its category
#           - Create the category folder if it doesn’t exist
#           - Move the file into the category folder
# Step 6: Print a summary of what was moved

# Standard library imports:
# os  → for interacting with the file system (paths, directories, file checks)
# sys → for controlling script exit with status codes (useful for automation/CI)
import os 
import sys
#next we are going to check whether the path exists or not , I mean the folder which
# we are asking to organize is existing or not by building a fun for reusability.
def get_folder_path()->str: # function name and saying return output as string
    folder_path=input("Enter the path : ").strip()# taking the path as input and to remove any accidental space we added strip
    if not os.path.isdir(folder_path): #check os path exists or not, if not 
        print("Inalid path, Kindly recheck it and try again") # tell user its invalid
        sys.exit(1) # and exist the system no need to check anything
    return folder_path #but if path is right, and true then it doesn't fo into if block and return the path.

# Second function to give all the files in the folder
def list_files_in_folder(folder_path: str) -> list[str]:
    all_items=os.listdir(folder_path)#listing all items in the folder
    files_only=[name for name in all_items if os.path.isfile(os.path.join(folder_path,name))]
    return files_only

# third function to sort the files in to the categores

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Videos": [".mp4", ".mov", ".avi"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".js", ".html", ".css"],
}

def classify_file(file_name: str) -> str:
    """
    Classify a file into a category based on its extension.

    Args:
        file_name: Name of the file (e.g., 'photo.jpg').

    Returns:
        str: Category name (e.g., 'Images'), or 'Others' if no match.

    Complexity:
        - Checking each category: O(k) where k = number of categories.
        - In practice, k is small, so this is near O(1).
    """
    _, ext = os.path.splitext(file_name)  # ('photo', '.jpg')
    ext = ext.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"

def ensure_dir(path: str) -> None:
    """
    Create directory if it does not exist (idempotent).
    Complexity: O(1) average for the existence check + create.
    """
    if not os.path.exists(path):
        os.mkdir(path)  # could use os.makedirs(path, exist_ok=True) for nested paths


def safe_move(src_path: str, dst_dir: str) -> str:
    """
    Move src_path into dst_dir. If a name collision happens, append _1, _2, ...
    Returns the final destination path.
    Complexity: Worst-case O(m) if many clashes (file_1, file_2, ...), usually ~O(1).
    """
    ensure_dir(dst_dir)

    base_name = os.path.basename(src_path)
    name, ext = os.path.splitext(base_name)

    candidate = os.path.join(dst_dir, base_name)

    # If no collision, move directly
    if not os.path.exists(candidate):
        os.replace(src_path, candidate)  # atomic-ish on same filesystem
        return candidate

    # Resolve collisions by suffixing _1, _2, ...
    i = 1
    while True:
        new_name = f"{name}_{i}{ext}"
        candidate = os.path.join(dst_dir, new_name)
        if not os.path.exists(candidate):
            os.replace(src_path, candidate)
            return candidate
        i += 1


def organize_folder(folder_path: str) -> dict[str, int]:
    """
    Organize files in folder_path into category subfolders.
    Returns a summary dict: {category: count_moved}.
    Complexity:
        - Listing files: O(n)
        - Per file: classification ~O(1), ensure_dir O(1), move ~O(1) average
        - Overall: O(n)
    """
    files = list_files_in_folder(folder_path)
    moved_counts: dict[str, int] = {}

    for fname in files:
        category = classify_file(fname)
        target_dir = os.path.join(folder_path, category)
        src_path = os.path.join(folder_path, fname)

        final_dst = safe_move(src_path, target_dir)
        moved_counts[category] = moved_counts.get(category, 0) + 1
        print(f"Moved: {fname} → {os.path.basename(final_dst)} in {category}/")

    return moved_counts

#now lets add the files to those categories, before that lets create the folders if they dont exist and push it.

#Moving logic
# run only if script is exevuted directly, not imported as module
if __name__ =="__main__":
    path=get_folder_path()
    print(f" {path} is valid path")
    files=list_files_in_folder(path)
    print(f" Found {len(files)} files:")
    summary = organize_folder(path)
    print("\nSummary:")
    if not summary:
        print("No files moved.")
    else:
        total = 0
        for cat, count in sorted(summary.items()):
            print(f"- {cat}: {count}")
            total += count
        print(f"Total moved: {total}")# C:\Users\tarak\OneDrive\Desktop\opt



