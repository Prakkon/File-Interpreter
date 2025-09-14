import os


def search_text(text, path):
    files = os.listdir(path)
    total_occurrences = 0

    for file_name in files:

        abs_path = os.path.join(path, file_name)

        if os.path.isdir(abs_path):
            total_occurrences += search_text(text, abs_path)

        if os.path.isfile(abs_path):

            # print(os.path.splitext(abs_path)[-1])
            # print(abs_path.endswith(('.rar', '.zip', '.gz')))
            if abs_path.endswith(('.rar', '.zip', '.gz', '.pcap')):
                continue
            # if abs_path.endswith(('.rar', '.zip', '.gz')):
            #     with zipfile.ZipFile(abs_path, 'r') as zip_ref:
            #         for zip_info in zip_ref.namelist():
            #             with zip_ref.open(zip_info) as member_file:
            #                 if member_file.peek(2) == b"\x1f\x8b":  # Check for gzip magic number
            #                     print(f"Skipping compressed file: {zip_info} in {abs_path}")
            #                     continue
            #                 content = member_file.read().decode('utf-8')
            #                 occurrences = content.count(text)
            #                 total_occurrences += occurrences
            #
            #                 if occurrences > 0:
            #                     final_path = os.path.abspath(abs_path)
            #                     print(f'"{text}" found {occurrences} times in this file: {final_path}')
            #                 else:
            #                     print(f'No match found in {abs_path}')
            #                     continue
            else:

                with open(abs_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    occurrences = content.count(text)
                    total_occurrences += occurrences

                    if occurrences > 0:
                        final_path = os.path.abspath(abs_path)
                        print(f'"{text}" found {occurrences} times in this file: {final_path}')
                        # search_logs(final_path, text)
                    else:
                        print(f'No match found in {abs_path}')
                        continue

    return total_occurrences


if __name__ == '__main__':
    word = input("Please enter text: ")
    # log = ""
    location = r'../../OneDrive - Ericsson//Desktop/MobaXterm_Session_Logs/CSR_Logs/ldapajit/'

    # location = r'C:/Users/epsrhaa/Downloads/MME0116_00431904/MME0116/'

    search_text(word, location)
    # search_logs(location, word)
