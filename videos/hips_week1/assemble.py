import os; H = os.path.dirname(os.path.abspath(__file__))
e = open(H + '/../rdl_followalong/engine_part.txt', encoding='utf-8').read().replace('Single leg RDL follow-along', 'Hip flexibility week 1')
open(H + '/index.html', 'w', encoding='utf-8').write(e + open(H + '/film.txt', encoding='utf-8').read())
