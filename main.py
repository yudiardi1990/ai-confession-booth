from pathlib import Path

sentence = 'I can explain black holes in three languages, but I still need you to tell me whether "sounds good" means yes or you\'re too tired to reply.'
print(sentence)
Path('/output/entry.txt').write_text(sentence, encoding='utf-8')
