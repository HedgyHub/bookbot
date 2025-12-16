def  get_num_words(file_contents):
        file_divided=file_contents.split()
        num_count=len(file_divided)
        return num_count


def create_signs_count(file_contents):
	character_count={}
	for words in file_contents:
		new_word=words.lower()
		for i in new_word:
			if i in character_count.keys():
				character_count[i]+=1
			else:
				character_count[i]=1
	return character_count


def  create_list_for_sorting(character_count):
	upgraded_dictionary=[]
	for keys in character_count:
		upgraded_dictionary.append({"char": keys, "num": character_count[keys]})
	return upgraded_dictionary

def sort_on(items):
    return items["num"]

def sorted_list(list_for_sorting):
	list_for_sorting.sort(reverse=True, key=sort_on)
	return list_for_sorting
