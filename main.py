meme_dict = {
            "BUILDAR": "Melhorar um personagem no jogo de modo que ele fique mais forte",
            "CRITAR": "Causar um dano crítico, isto é, maior que o normal",
            "COMP": "Abriviação para 'Composição de time', usando em jogos onde você controla mais de um personagem, especificamente quando o jogo lhe dá a opção de escolher que personagens quer escolher."
            "META": "Utilizado normalmente em jogos do tipo 'GACHA', no qual os personagens que se saem melhor no jogo no momento entram nessa categoria."
            "ENDGAME": "Representa conteúdos acessíveis para jogadores que já completaram a maior parte do jogo, estando no 'final do jogo'"
            }

word = input("Digite uma gíria de jogo moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Desculpe, mas esta palavra ainda não está no dicionário!")
