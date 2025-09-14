import re
import os


def search_logs(path, search_term):
    """
    Search for a term in the log data from a file and return matching log entries.
    If the path is a directory, the function recursively searches all files in the directory.

    Parameters:
    file_path (str): The path to the log file or directory.
    search_term (str): The term to search for.

    Returns:
    list: A list of matching log entries.
    """
    # all_matches = []
    matches = []
    fName = ""
    # If it's a directory, traverse the directory recursively
    if os.path.isdir(path):
        print("Checkpoint 1")

        for root, dirs, files in os.walk(path):
            print("checkpoint 2")
            for file in files:
                file_full_path = os.path.join(root, file)
                print(file_full_path)
                print("Checkpoint 3")
                # Recursively call search_logs for each file in the directory

                matches.extend(search_logs(file_full_path, search_term))

    elif os.path.isfile(path):
        print("Checkpoint 6")
        with open(path, 'r', encoding="utf8") as f:
            log_data = f.read()

        pattern = rf".*{re.escape(search_term)}.*\n?"
        matches = re.findall(pattern, log_data, re.IGNORECASE)
        matches.extend(matches)
        fName = os.path.basename(path).split('/')[-1]


    return matches,fName


def get_directory_path():
    """Gets a directory path from the user."""

    while True:
        path = input("Enter directory path: ")
        if os.path.isdir(path):
            return path
        else:
            print("Invalid directory path. Please try again.")


if __name__ == '__main__':
    user_input = input("Please enter text: ")
    # log = ""
    file_path = get_directory_path()
    # search_text(word, location)
    # title = os.path.basename(file_path)
    # title = os.path.basename(path).split('/')[-1] ## FILE
    # NOT WORKING AS INTENDED
    # print("This is the title", title)
    results, title = search_logs(file_path, user_input)
    print("THE TITLE:   ", title)
    logExp = file_path + "/" + title + "_LOG_EXTRACT"
    print("Checkpoint 4")
    if results:
        print("Checkpoint 5")
        for result in results:
            result = str(title) + "_" + result
            # print(result)
            output = open(logExp, 'w+')
            output.write(result)
    else:
        print(f"No log entries found containing the word/expression: {user_input}")
