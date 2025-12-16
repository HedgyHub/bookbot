import os
import sys

def get_book_text(filepath):
	with open(filepath) as f:
		file_contents = f.read()
	return file_contents


from stats import get_num_words

from stats import create_signs_count

from stats import create_list_for_sorting

from stats import sorted_list

def main():
	if len(sys.argv)==2:
		book_name=sys.argv[1]
		final_sorted=create_list_for_sorting(create_signs_count(get_book_text(book_name)))
		sorted_dictionaries=sorted_list(final_sorted)
		print(f"============ BOOKBOT ============{os.linesep}Analyzing book found at " + book_name)
		print(f"----------- Word Count ----------{os.linesep}Found " + str(get_num_words(get_book_text(book_name)))  + " total words")
		print("--------- Character Count -------")
		for item in sorted_dictionaries:
			if item["char"].isalpha():
				print(item["char"] + ": " + str(item["num"]))
		print("============= END ==============")
	else:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
main()
