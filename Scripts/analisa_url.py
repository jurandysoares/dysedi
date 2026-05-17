from urllib.parse import urlsplit, parse_qs

URL = 'https://www.facebook.com/nd/?photo.php&fbid=3777525382382388&set=a.3774153846052875&type=3&aref=1778972030982478&medium=email&mid=651f6ea62d67cG5af38e052605G651f733f8d94eG4ec&bcode=2.1778979932.Ab1MrCfvU_7IRrvqui9jlTLpyUI&n_m=kakakakaka%40gmail.com&n_sg=Q6bPBAIjz8aowTd1663hlVIUMFHeDoDBle6DREoYZwC8dWgAgQ'

url = urlsplit(URL)
qs = parse_qs(url.query)

for chave,valor in qs.items():
    print(f'{chave}: {valor[0]}')
